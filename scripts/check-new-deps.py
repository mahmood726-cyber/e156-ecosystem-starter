#!/usr/bin/env python3
"""check-new-deps.py -- before you install a package an AI agent added, check
that it really exists and is not brand new.

WHAT IT IS. A check you run on any change where an agent added a dependency:

    diff     compare dependency files against a git ref (default origin/main)
             and check every package name that was ADDED
    names    check package names you type in, before you `pip install` them

Files read in diff mode: requirements*.txt, requirements*.in, pyproject.toml
(PyPI) and R DESCRIPTION files (CRAN), wherever they sit in the repo.

For each new name it asks the public registry (pypi.org, or crandb.r-pkg.org
for CRAN) two questions: does this package exist, and when was it first
published? A name that does not exist, has no releases, or was first published
less than --min-age-days ago (default 30) is flagged.

WHY IT EXISTS. Language models invent package names, and attackers register
the invented names so that the next agent that "remembers" them installs malware
("slopsquatting"). Evidence:
  - Churilov (arXiv:2605.17062): 5 models, 199,845 prompts; 4.62-6.10% of
    suggested packages did not exist; 127 invented names were shared by all
    five models, and 53 of them were still free for anyone to register.
  - Wang et al. (arXiv:2610.09264) and Liu et al. (arXiv:2605.09594): a poisoned
    rule file or agent Skill can steer an agent to an attacker's package. The
    agent's own judgment is the thing being attacked, so the check has to sit
    outside it.
The kit's hash-pinned CI lock protects CI only. Nothing checked a name an agent
added to a project's own requirements before someone ran `pip install`.

USAGE
    python scripts/check-new-deps.py diff                      # vs origin/main
    python scripts/check-new-deps.py diff --base main --root path/to/project
    python scripts/check-new-deps.py names requests numpy
    python scripts/check-new-deps.py names --ecosystem cran metafor
    python scripts/check-new-deps.py --selftest                # offline; proves it fires, and does not

    --allow NAME      you checked this name by hand (for example an internal or
                      Bioconductor package); report it as ALLOWED. Repeatable.
    --min-age-days N  flag packages first published fewer than N days ago (30)
    --json            machine-readable output

VERDICTS -- the same three the rest of this kit uses.
    CLEAN          0   every new name exists, has releases, and is older than
                       --min-age-days (or there were no new names)
    DEFECTS-FOUND  1   a new name is MISSING from the registry, has NO-RELEASES,
                       or is TOO-NEW
    INCONCLUSIVE   2   could not tell: the registry was unreachable, the git ref
                       is unknown, or a dependency file could not be read.
                       "Could not check" is never reported as a pass.

WHAT IT DOES NOT CHECK, named rather than implied.
  - Whether an existing, old package is safe or the one you meant: a typo of a
    real package (reqeusts) that someone registered years ago passes. Read the
    names. This catches invented names and freshly registered ones.
  - Packages installed straight from the shell (`pip install x`) without being
    written to a dependency file: use `names` before installing.
  - Direct URL / path / VCS requirements (`pkg @ https://...`, `-e .`, `git+`):
    listed as not checked.
  - Transitive dependencies, lock files, conda, npm, and Bioconductor (which is
    not on CRAN: such a name shows as MISSING; check it and use --allow).
  - Anything, unless someone runs it: no CI job or hook calls it. It needs the
    network.

Standard library only, no API key, no model call. MIT-licensed.
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

try:
    import tomllib
except ImportError:  # Python < 3.11
    tomllib = None

VERSION = "1.0.0"

VERDICT_CODE = dict([("CLEAN", 0), ("DEFECTS-FOUND", 1), ("INCONCLUSIVE", 2)])
FLAGGED = ("MISSING", "NO-RELEASES", "TOO-NEW")

PYPI_FILES = ("requirements*.txt", "requirements*.in", "pyproject.toml")
CRAN_FILES = ("DESCRIPTION",)
R_BASE = {"R", "base", "compiler", "datasets", "graphics", "grDevices", "grid", "methods",
          "parallel", "splines", "stats", "stats4", "tcltk", "tools", "utils"}
NAME_RE = re.compile(r"^\s*([A-Za-z0-9][A-Za-z0-9._-]*)")


def normalize(name: str, ecosystem: str = "pypi") -> str:
    """PyPI names compare case- and separator-insensitively (PEP 503); CRAN names exactly."""
    return re.sub(r"[-_.]+", "-", name).lower() if ecosystem == "pypi" else name


# --------------------------------------------------------------------------
# Parsing dependency files -> (set of names, list of entries not checked)
# --------------------------------------------------------------------------

def _requirement_name(spec: str):
    spec = spec.split("#", 1)[0].strip()
    if not spec:
        return None, None
    if "://" in spec or " @ " in spec or spec.startswith((".", "/", "git+")) or re.search(r"@\s*\S", spec.split(";")[0]):
        return None, spec
    m = NAME_RE.match(spec)
    return (m.group(1), None) if m else (None, spec)


def parse_requirements(text: str):
    names, unchecked = set(), []
    for line in text.splitlines():
        line = line.strip().rstrip("\\").strip()
        if not line or line.startswith(("#", "-")):  # comments, -r/-e/-c/--hash/--index-url
            continue
        name, skipped = _requirement_name(line)
        if name:
            names.add(name)
        elif skipped:
            unchecked.append(skipped)
    return names, unchecked


def parse_pyproject(text: str):
    if tomllib is None:
        raise ValueError("pyproject.toml needs Python 3.11+ (tomllib) to read")
    data = tomllib.loads(text)
    project = data.get("project", {})
    specs = list(project.get("dependencies", []))
    for group in project.get("optional-dependencies", {}).values():
        specs.extend(group)
    for group in data.get("dependency-groups", {}).values():
        specs.extend(s for s in group if isinstance(s, str))  # skip {include-group = ...}
    names, unchecked = set(), []
    for spec in specs:
        name, skipped = _requirement_name(spec)
        if name:
            names.add(name)
        elif skipped:
            unchecked.append(skipped)
    return names, unchecked


def parse_description(text: str):
    fields, current = {}, None
    for line in text.splitlines():
        if line[:1].isspace() and current:
            fields[current] += " " + line.strip()
        elif ":" in line:
            current, value = line.split(":", 1)
            current = current.strip()
            fields[current] = value.strip()
    names = set()
    for field in ("Depends", "Imports", "LinkingTo", "Suggests"):
        for item in fields.get(field, "").split(","):
            name = re.sub(r"\(.*?\)", "", item).strip()
            if name and name not in R_BASE:
                names.add(name)
    return names, []


def parse_file(path: str, text: str):
    """(ecosystem, names, unchecked) for one dependency file."""
    base = os.path.basename(path)
    if base == "DESCRIPTION":
        return ("cran",) + parse_description(text)
    if base == "pyproject.toml":
        return ("pypi",) + parse_pyproject(text)
    return ("pypi",) + parse_requirements(text)


def is_dependency_file(path: str) -> bool:
    base = os.path.basename(path)
    return any(fnmatch.fnmatch(base, pat) for pat in PYPI_FILES + CRAN_FILES)


# --------------------------------------------------------------------------
# Registry lookups
# --------------------------------------------------------------------------

def http_fetch(url: str, timeout: int = 20):
    """(status, parsed JSON or None). Network failure raises OSError."""
    req = urllib.request.Request(url, headers={"User-Agent": "e156-check-new-deps/" + VERSION,
                                               "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        return exc.code, None


def registry_url(name: str, ecosystem: str) -> str:
    if ecosystem == "cran":
        return "https://crandb.r-pkg.org/%s/all" % name
    return "https://pypi.org/pypi/%s/json" % name


def _parse_time(value: str):
    value = value.strip().replace("Z", "+00:00")
    if len(value) == 10:  # a bare date
        value += "T00:00:00+00:00"
    dt = datetime.fromisoformat(value)
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def first_release(data: dict, ecosystem: str):
    """Earliest publication time in a registry record, or None if it has no releases."""
    times = []
    if ecosystem == "cran":
        times = [t for t in (data.get("timeline") or {}).values() if t]
    else:
        for files in (data.get("releases") or {}).values():
            times.extend(f.get("upload_time_iso_8601") or f.get("upload_time") for f in files)
        times = [t for t in times if t]
    return min((_parse_time(t) for t in times), default=None)


def lookup(name: str, ecosystem: str, fetch, now: datetime, min_age_days: int) -> dict:
    row = dict(name=name, ecosystem=ecosystem, status="", first_release=None, detail="")
    try:
        status, data = fetch(registry_url(name, ecosystem))
    except (OSError, ValueError) as exc:
        row.update(status="UNREACHABLE", detail=str(exc))
        return row
    if status == 404:
        row.update(status="MISSING", detail="not on %s" % ecosystem.upper())
        return row
    if status != 200 or not isinstance(data, dict):
        row.update(status="UNREACHABLE", detail="registry answered HTTP %s" % status)
        return row
    try:
        first = first_release(data, ecosystem)
    except (ValueError, AttributeError, TypeError) as exc:
        row.update(status="UNREACHABLE", detail="registry record unreadable: %s" % exc)
        return row
    if first is None:
        row.update(status="NO-RELEASES", detail="the name is registered but nothing was ever published")
        return row
    row["first_release"] = first.date().isoformat()
    age = (now - first).days
    if age < min_age_days:
        row.update(status="TOO-NEW", detail="first published %d days ago" % age)
    else:
        row.update(status="OK", detail="first published %s" % row["first_release"])
    return row


def check_names(wanted, fetch, now=None, min_age_days=30, allow=()):
    """wanted: iterable of (ecosystem, name). Returns the result dict."""
    now = now or datetime.now(timezone.utc)
    allowed = {normalize(a, "pypi") for a in allow} | set(allow)
    rows = []
    for ecosystem, name in sorted(set(wanted), key=lambda p: (p[0], p[1].lower())):
        if name in allowed or normalize(name, ecosystem) in allowed:
            rows.append(dict(name=name, ecosystem=ecosystem, status="ALLOWED",
                             first_release=None, detail="checked by hand (--allow)"))
        else:
            rows.append(lookup(name, ecosystem, fetch, now, min_age_days))
    return rows


def verdict_for(rows, problems=()):
    flagged = [r for r in rows if r["status"] in FLAGGED]
    unreachable = [r for r in rows if r["status"] == "UNREACHABLE"]
    if flagged:
        return "DEFECTS-FOUND", "%d of %d new package names failed the check" % (len(flagged), len(rows))
    if problems:
        return "INCONCLUSIVE", "; ".join(problems)
    if unreachable:
        return "INCONCLUSIVE", "%d package names could not be checked (registry unreachable)" % len(unreachable)
    if not rows:
        return "CLEAN", "no new package names"
    return "CLEAN", "all %d new package names exist and are older than the age threshold" % len(rows)


# --------------------------------------------------------------------------
# diff mode: names added relative to a git ref
# --------------------------------------------------------------------------

def _git(root: str, *args: str):
    return subprocess.run(["git", "-C", root] + list(args), capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def added_names(root: str, base: str):
    """({(ecosystem, name)}, unchecked entries, problems) for names added since `base`."""
    problems, unchecked, added = [], [], set()
    if _git(root, "rev-parse", "--verify", "--quiet", base + "^{commit}").returncode != 0:
        return added, unchecked, ["git ref %r not found (fetch it, or pass --base)" % base]
    now_files = _git(root, "ls-files", "--cached", "--others", "--exclude-standard").stdout.splitlines()
    base_files = _git(root, "ls-tree", "-r", "--name-only", base).stdout.splitlines()
    for path in sorted(p for p in set(now_files) | set(base_files) if is_dependency_file(p)):
        full = os.path.join(root, path)
        try:
            after_text = open(full, encoding="utf-8").read() if os.path.isfile(full) else ""
            shown = _git(root, "show", "%s:%s" % (base, path))
            before_text = shown.stdout if shown.returncode == 0 else ""
            eco, after, skipped = parse_file(path, after_text)
            _, before, _ = parse_file(path, before_text)
        except (OSError, ValueError) as exc:
            problems.append("%s could not be read: %s" % (path, exc))
            continue
        before_norm = {normalize(n, eco) for n in before}
        added |= {(eco, n) for n in after if normalize(n, eco) not in before_norm}
        unchecked.extend("%s: %s" % (path, s) for s in skipped)
    return added, unchecked, problems


# --------------------------------------------------------------------------
# Output
# --------------------------------------------------------------------------

def report(result: dict) -> int:
    print("check-new-deps v%s" % result["version"])
    for row in result["rows"]:
        print("  %-12s %-5s %-30s %s" % (row["status"], row["ecosystem"], row["name"], row["detail"]))
    for entry in result["unchecked"]:
        print("  NOT CHECKED  %s" % entry)
    print()
    print("%s: %s" % (result["verdict"], result["reason"]))
    if result["verdict"] == "DEFECTS-FOUND":
        print("Do not install these. A MISSING name was probably invented by the model; a")
        print("TOO-NEW or NO-RELEASES name may have been registered to catch exactly that.")
        print("Find the real package the code needs, or, if you have checked a name yourself,")
        print("re-run with --allow NAME.")
    return VERDICT_CODE[result["verdict"]]


def build_result(rows, unchecked=(), problems=()):
    verdict, reason = verdict_for(rows, problems)
    return dict(version=VERSION, verdict=verdict, reason=reason, rows=rows, unchecked=list(unchecked))


# --------------------------------------------------------------------------
# Selftest -- offline, BOTH DIRECTIONS, plus the inconclusive one.
# --------------------------------------------------------------------------

NOW = datetime(2026, 12, 10, tzinfo=timezone.utc)


def fake_registry(url: str):
    """A tiny stand-in for pypi.org / crandb, so the selftest and CI need no network."""
    records = {
        "https://pypi.org/pypi/requests/json":
            {"releases": {"2.0.0": [{"upload_time_iso_8601": "2013-09-24T00:00:00Z"}]}},
        "https://pypi.org/pypi/fresh-pkg/json":
            {"releases": {"0.1": [{"upload_time_iso_8601": "2026-12-05T10:00:00Z"}]}},
        "https://pypi.org/pypi/empty-pkg/json": {"releases": {}},
        "https://crandb.r-pkg.org/metafor/all": {"timeline": {"0.5-0": "2009-06-05"}},
    }
    if "unreachable" in url:
        raise OSError("network down (simulated)")
    if url in records:
        return 200, records[url]
    return 404, None


def selftest() -> int:
    failures = []
    cases = [
        ("a real, old PyPI package", [("pypi", "requests")], "CLEAN"),
        ("a real, old CRAN package", [("cran", "metafor")], "CLEAN"),
        ("no new names", [], "CLEAN"),
        ("an invented PyPI name", [("pypi", "requests-pro-auth-helper")], "DEFECTS-FOUND"),
        ("an invented CRAN name", [("cran", "metaforPlus")], "DEFECTS-FOUND"),
        ("a name registered 5 days ago", [("pypi", "fresh-pkg")], "DEFECTS-FOUND"),
        ("a name with no releases", [("pypi", "empty-pkg")], "DEFECTS-FOUND"),
        ("a registry that cannot be reached", [("pypi", "unreachable-x")], "INCONCLUSIVE"),
    ]
    for label, wanted, want in cases:
        got = build_result(check_names(wanted, fake_registry, NOW))["verdict"]
        if got != want:
            failures.append("%s gave %s, not %s" % (label, got, want))
    allowed = check_names([("pypi", "Fresh_Pkg")], fake_registry, NOW, allow=["fresh-pkg"])
    if build_result(allowed)["verdict"] != "CLEAN":
        failures.append("--allow did not cover a differently spelled PyPI name")
    names, _ = parse_requirements("Requests>=2 \\\n    --hash=sha256:ab\n# c\n-r base.txt\nnumpy[fast]==2; python_version>'3'\n")
    if names != {"Requests", "numpy"}:
        failures.append("requirements parsing gave %s" % sorted(names))
    if failures:
        for f in failures:
            print("SELFTEST FAIL: %s" % f)
        return VERDICT_CODE["DEFECTS-FOUND"]
    print("selftest OK -- real, old packages are CLEAN; invented, brand-new and empty names")
    print("are DEFECTS-FOUND; an unreachable registry is INCONCLUSIVE, never a pass.")
    return VERDICT_CODE["CLEAN"]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Check that package names an agent added really exist and are not brand new.",
        epilog="Verdicts: CLEAN=0, DEFECTS-FOUND=1, INCONCLUSIVE=2.",
    )
    ap.add_argument("--selftest", action="store_true", help="offline; prove it fires, and that it does not")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--allow", action="append", default=[], metavar="NAME",
                        help="a name you checked by hand; repeatable")
    common.add_argument("--min-age-days", type=int, default=30)
    common.add_argument("--json", action="store_true", help="machine-readable output")
    sub = ap.add_subparsers(dest="action")
    d = sub.add_parser("diff", parents=[common], help="check names added since a git ref")
    d.add_argument("--base", default="origin/main")
    d.add_argument("--root", default=".")
    n = sub.add_parser("names", parents=[common], help="check names given on the command line")
    n.add_argument("packages", nargs="+")
    n.add_argument("--ecosystem", choices=("pypi", "cran"), default="pypi")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()
    if args.action == "diff":
        wanted, unchecked, problems = added_names(args.root, args.base)
    elif args.action == "names":
        wanted, unchecked, problems = {(args.ecosystem, p) for p in args.packages}, [], []
    else:
        ap.error("choose diff or names (or --selftest)")
        return VERDICT_CODE["INCONCLUSIVE"]
    rows = check_names(wanted, http_fetch, min_age_days=args.min_age_days, allow=args.allow)
    result = build_result(rows, unchecked, problems)
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
        return VERDICT_CODE[result["verdict"]]
    return report(result)


if __name__ == "__main__":
    sys.exit(main())
