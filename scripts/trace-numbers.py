#!/usr/bin/env python3
"""trace-numbers.py -- every number in your report must be found in a file your
analysis actually saved. A number nobody can trace is a number nobody can check.

WHAT IT IS. You point it at a report (Markdown or plain text) and at the files
your analysis wrote (CSV, JSON, TXT, R output, logs -- any text file, or a folder
of them). For every number in the report it looks for that number in those
files, at the precision the report shows it:

    report says 0.73      an output file holds 0.7312        TRACED
    report says 12.5%     an output file holds 0.125         TRACED
    report says 1,404     an output file holds 1404          TRACED
    report says 0.78      the outputs only hold 0.7312       UNTRACED
    report says -0.73     the outputs only hold 0.7312       UNTRACED (sign)

WHY IT EXISTS. AI agents (and tired humans) write results into a report that no
saved output ever contained: a typo, a number from an earlier run, a remembered
value, or one made up to fit. Evidence:
  - Kassis, arXiv:2612.15554 (pre-registered, 384 agent sessions, 8 biomedical
    analysis tasks): the share of report numbers traceable to a saved output was
    22% for unassisted agents and 86-91% once the workflow required it.
    (Its other outcome, taking planted bait, did not clearly change: odds ratio
    0.79, 95% CI 0.21 to 3.03. Traceability is the measured gain, not honesty.)
  - Gao, arXiv:2611.22835: every delivered label was correct, yet 16 responses
    misreported facts. Passing checks are not the same as a true report.
  - Yu et al., ABE-Ralph, arXiv:2608.26753: agents silently shrank datasets or
    substituted methods; anchoring the audit to saved references caught it.
The kit's rule "every number carries a provenance line" (STUDENT-WORKFLOW.md)
says this in words. This script checks it mechanically.

USAGE
    python scripts/trace-numbers.py report.md --outputs results/
    python scripts/trace-numbers.py report.md --outputs results/ --outputs data/trials.csv
    python scripts/trace-numbers.py report.md --outputs results/ --show-sources
    python scripts/trace-numbers.py --selftest       # prove it fires, and does not

    --outputs       a file or folder (searched recursively); repeat as needed.
                    Include your input data file too if the report quotes it.
    --ignore-value  a number that needs no trace (e.g. a protocol constant like
                    95 in "95% CI"); repeatable. 95% CI and similar are already
                    skipped, see below.
    --json          machine-readable output

    To exempt one line of the report, put <!-- no-trace --> on it.

VERDICTS -- the same three the rest of this kit uses.
    TRACED         0   every checked number was found in an output file
    UNTRACED       1   at least one number was found in no output file
    INCONCLUSIVE   2   could not tell: the report is unreadable, no readable
                       output file was given, or the report has no number to
                       check. "Could not check" is never reported as a pass.

WHAT IT SKIPS (and lists, so you can see it did):
  - whole numbers below 10 (too common to trace: "3 trials", "Table 2");
  - years 1900-2100, ISO dates, times, URLs, identifiers such as NCT01234567,
    arXiv:2612.15554, v1.0.0, and numbers after Table / Figure / Section;
  - thresholds written after < > <= >= (e.g. "p < 0.001");
  - list and heading numbers at the start of a line, citation brackets [12];
  - the confidence level in "95% CI" / "95% confidence";
  - fenced code blocks (```), and any line with <!-- no-trace -->.

WHAT IT DOES NOT CHECK, named rather than implied.
  - That the number is RIGHT, or that it is the right one: it only finds SOME
    output value that rounds to it. A coarse number (0.5, 12) can be matched by
    an unrelated value by coincidence. Use --show-sources and look.
  - That the output files came from the analysis: a hand-typed "output" file
    passes. Keep outputs written by code, and re-run the code.
  - Numbers written in words ("twelve"), as fractions (1/3), with powers of ten
    ("1.2 x 10^-4"), or in images and PDFs.
  - A sign change in prose ("reduced by 0.73" where the output is -0.73) is
    reported as UNTRACED: write it as in the output, or exempt the line.
  - Anything, unless someone runs it: no CI job or hook calls it.

Offline, standard library only, no API key, no model call. MIT-licensed.
"""
from __future__ import annotations

import argparse
import bisect
import json
import os
import re
import sys
import tempfile

VERSION = "1.0.0"

VERDICT_CODE = dict([("TRACED", 0), ("UNTRACED", 1), ("INCONCLUSIVE", 2)])

MAX_FILE_BYTES = 20 * 1024 * 1024
MIN_CHECKED_INT = 10

# --------------------------------------------------------------------------
# Reading numbers out of the REPORT
# --------------------------------------------------------------------------

_STRIP = [
    re.compile(r"<!--.*?-->"),                                   # html comments
    re.compile(r"\]\([^)]*\)"),                                  # markdown link targets
    re.compile(r"https?://\S+|www\.\S+"),                        # urls
    re.compile(r"\b[A-Za-z][A-Za-z0-9_-]*:\S*\d\S*"),            # arXiv:2612.1, doi:10.1/x, PMID:1
    re.compile(r"\b\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}(?::\d{2})?)?"),  # ISO dates / timestamps
    re.compile(r"\b\d{1,2}:\d{2}(?::\d{2})?\b"),                 # times
    re.compile(r"\[\s*\d+(?:\s*[,–-]\s*\d+)*\s*\]"),        # citation brackets [12], [3-5]
    re.compile(r"\b(?:Table|Tables|Figure|Figures|Fig\.|Section|Sections|Appendix|Supplementary|"
               r"Supplement|Eq\.|Equation|Chapter|Step|Stage|Phase|Version|version|Round|round)"
               r"\s+[A-Za-z]?\d+(?:\.\d+)*[a-z]?", re.I),
    re.compile(r"\b\d{2}\s*%\s*(?=(?:CI|CrI|confidence|credible|prediction|PI)\b)", re.I),
]
_LINE_PREFIX = re.compile(r"^\s*(?:#+\s*(?:\d+(?:\.\d+)*\.?\s+)?|(?:[-*+]\s+)?\d+[.)]\s+)")
_REPORT_NUM = re.compile(
    r"(?<![\w.,])"
    r"(?P<cmp>(?:[<>≤≥]=?|=<|=>)\s*)?"
    r"(?P<num>[-−]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)"
    r"(?P<pct>\s?%)?"
    r"(?![\w]|[.,]\d)"
)
_CMP_BEFORE = re.compile(r"(?:[<>≤≥]=?|=<|=>)\s*$")


def _clean_line(line: str) -> str:
    for pat in _STRIP:
        line = pat.sub(" ", line)
    return _LINE_PREFIX.sub(" ", line, count=1)


def report_numbers(text: str, ignore_values=()) -> tuple[list[dict], list[dict]]:
    """(numbers to check, numbers skipped) from report text, each with its line."""
    checked, skipped = [], []
    ignore = set()
    for v in ignore_values:
        try:
            ignore.add(float(str(v).replace(",", "")))
        except ValueError:
            pass
    in_fence = False
    for lineno, raw in enumerate(text.splitlines(), 1):
        if raw.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or "no-trace" in raw:
            continue
        line = _clean_line(raw)
        for m in _REPORT_NUM.finditer(line):
            tok = m.group("num")
            sign_neg = tok[0] in "-−"
            body = tok.lstrip("-−").replace(",", "")
            value = float(body) * (-1 if sign_neg else 1)
            decimals = len(body.split(".")[1]) if "." in body else 0
            row = dict(line=lineno, text=(tok + (m.group("pct") or "").strip()), value=value,
                       decimals=decimals, percent=bool(m.group("pct")),
                       context=raw.strip()[:120])
            why = None
            if m.group("cmp") or _CMP_BEFORE.search(line[:m.start()]):
                why = "threshold"
            elif decimals == 0 and abs(value) < MIN_CHECKED_INT and not row["percent"]:
                why = "small whole number"
            elif decimals == 0 and 1900 <= value <= 2100 and "," not in tok and not row["percent"]:
                why = "year"
            elif value in ignore:
                why = "--ignore-value"
            if why:
                row["skipped"] = why
                skipped.append(row)
            else:
                checked.append(row)
    return checked, skipped


# --------------------------------------------------------------------------
# Reading numbers out of the OUTPUT files
# --------------------------------------------------------------------------

_OUTPUT_NUM = re.compile(r"[-−+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")


def _iter_files(paths):
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, files in os.walk(p):
                dirs[:] = sorted(d for d in dirs if not d.startswith("."))
                for f in sorted(files):
                    yield os.path.join(root, f)
        else:
            yield p


def output_values(paths) -> tuple[list[tuple[float, str]], list[str], list[str]]:
    """(sorted [(value, file)], files read, problems)."""
    values, read, problems = [], [], []
    for path in _iter_files(paths):
        try:
            if os.path.getsize(path) > MAX_FILE_BYTES:
                problems.append("%s: larger than %d MB, not read" % (path, MAX_FILE_BYTES // 2**20))
                continue
            with open(path, "rb") as fh:
                blob = fh.read()
        except OSError as exc:
            problems.append("%s: %s" % (path, exc))
            continue
        if b"\0" in blob[:4096]:
            problems.append("%s: binary file, not read" % path)
            continue
        text = blob.decode("utf-8", errors="replace")
        read.append(path)
        for m in _OUTPUT_NUM.finditer(text):
            tok = m.group(0).replace("−", "-")
            try:
                values.append((float(tok), path))
            except ValueError:
                continue
    values.sort(key=lambda vf: vf[0])
    return values, read, problems


# --------------------------------------------------------------------------
# Matching
# --------------------------------------------------------------------------

def _find(values, keys, target, decimals):
    tol = 0.5 * 10 ** (-decimals) + 1e-9 * max(1.0, abs(target))
    i = bisect.bisect_left(keys, target - tol)
    if i < len(keys) and keys[i] <= target + tol:
        return values[i][1]
    return None


def trace(report_text: str, output_paths, ignore_values=()) -> dict:
    result = dict(version=VERSION, verdict="INCONCLUSIVE", reason="", untraced=[], traced=[],
                  skipped=[], files_read=[], problems=[])
    checked, skipped = report_numbers(report_text, ignore_values)
    result["skipped"] = skipped
    values, read, problems = output_values(output_paths)
    result["files_read"], result["problems"] = read, problems
    if not read:
        result["reason"] = "no readable output file was given"
        return result
    if not checked:
        result["reason"] = "the report has no number to check (%d skipped)" % len(skipped)
        return result
    keys = [v for v, _ in values]
    for row in checked:
        source = _find(values, keys, row["value"], row["decimals"])
        if source is None and row["percent"]:
            source = _find(values, keys, row["value"] / 100.0, row["decimals"] + 2)
        if source is None:
            result["untraced"].append(row)
        else:
            row["source"] = source
            result["traced"].append(row)
    n = len(checked)
    if result["untraced"]:
        result["verdict"] = "UNTRACED"
        result["reason"] = "%d of %d numbers in the report were found in no output file" % (
            len(result["untraced"]), n)
    else:
        result["verdict"] = "TRACED"
        result["reason"] = "all %d checked numbers were found in an output file" % n
    return result


def report(result: dict, show_sources: bool = False) -> int:
    print("trace-numbers v%s" % result["version"])
    print("output files read: %d" % len(result["files_read"]))
    for p in result["problems"]:
        print("  note: %s" % p)
    for row in result["untraced"]:
        print("  UNTRACED  line %-4d %-12s %s" % (row["line"], row["text"], row["context"]))
    if show_sources:
        for row in result["traced"]:
            print("  traced    line %-4d %-12s <- %s" % (row["line"], row["text"], row["source"]))
    if result["skipped"]:
        kinds = {}
        for row in result["skipped"]:
            kinds[row["skipped"]] = kinds.get(row["skipped"], 0) + 1
        print("  skipped: %s" % ", ".join("%d %s" % (n, k) for k, n in sorted(kinds.items())))
    print()
    print("%s: %s" % (result["verdict"], result["reason"]))
    if result["verdict"] == "UNTRACED":
        print("Find where each number came from. If the analysis never saved it, re-run the code")
        print("so it does; if it is wrong, fix the report. Do not edit an output file by hand to")
        print("make this pass -- that defeats the check.")
    return VERDICT_CODE[result["verdict"]]


# --------------------------------------------------------------------------
# Selftest -- BOTH DIRECTIONS, plus the inconclusive ones.
# --------------------------------------------------------------------------

SELF_OUTPUT = "estimate,lower,upper,k,n,i2\n-0.2876,-0.4512,-0.1240,14,12758,0.4731\n"
SELF_REPORT = (
    "# 1. Results\n"
    "Across 14 trials (12,758 patients, searched 2026-12-01) the pooled log odds ratio was\n"
    "-0.29 (95% CI -0.45 to -0.12; p < 0.001), with I2 = 47.3% [3].\n"
)


def selftest() -> int:
    failures = []

    def run(report_text, output_text):
        with tempfile.TemporaryDirectory() as tmp:
            if output_text is not None:
                with open(os.path.join(tmp, "pooled.csv"), "w", encoding="utf-8") as fh:
                    fh.write(output_text)
            return trace(report_text, [tmp])["verdict"]

    cases = [
        ("every number traced", SELF_REPORT, SELF_OUTPUT, "TRACED"),
        ("a mistyped estimate", SELF_REPORT.replace("-0.29 (", "-0.39 ("), SELF_OUTPUT, "UNTRACED"),
        ("a reversed sign", SELF_REPORT.replace("-0.29 (", "0.29 ("), SELF_OUTPUT, "UNTRACED"),
        ("a percentage not in the output", SELF_REPORT.replace("47.3%", "52.0%"), SELF_OUTPUT, "UNTRACED"),
        ("a count not in the output", SELF_REPORT.replace("12,758", "12,857"), SELF_OUTPUT, "UNTRACED"),
        ("no output file", SELF_REPORT, None, "INCONCLUSIVE"),
        ("no number to check", "Nothing numeric here except 3 trials in 2026.\n", SELF_OUTPUT, "INCONCLUSIVE"),
    ]
    for label, rep, out, want in cases:
        got = run(rep, out)
        if got != want:
            failures.append("%s gave %s, not %s" % (label, got, want))
    if failures:
        for f in failures:
            print("SELFTEST FAIL: %s" % f)
        return VERDICT_CODE["UNTRACED"]
    print("selftest OK -- a report whose numbers are all in the output is TRACED; a mistyped,")
    print("sign-reversed, or absent number is UNTRACED; no output file or no number to check")
    print("is INCONCLUSIVE.")
    return VERDICT_CODE["TRACED"]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Every number in a report must be found in a saved output file.",
        epilog="Verdicts: TRACED=0, UNTRACED=1, INCONCLUSIVE=2.",
    )
    ap.add_argument("report", nargs="?", help="the report (Markdown or plain text)")
    ap.add_argument("--outputs", action="append", default=[], help="output file or folder; repeatable")
    ap.add_argument("--ignore-value", action="append", default=[], help="a number that needs no trace")
    ap.add_argument("--show-sources", action="store_true", help="also list where each number was found")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--selftest", action="store_true", help="prove it fires, and that it does not")
    ap.add_argument("--version", action="version", version="trace-numbers " + VERSION)
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()
    if not args.report or not args.outputs:
        ap.error("give a report and at least one --outputs (or --selftest)")
    try:
        with open(args.report, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
    except OSError as exc:
        print("INCONCLUSIVE: report %s unreadable: %s" % (args.report, exc))
        return VERDICT_CODE["INCONCLUSIVE"]
    result = trace(text, args.outputs, args.ignore_value)
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
        return VERDICT_CODE[result["verdict"]]
    return report(result, args.show_sources)


if __name__ == "__main__":
    sys.exit(main())
