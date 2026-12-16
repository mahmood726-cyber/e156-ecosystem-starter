# VICTOR mortality companion correction — version reconciliation

**HOLD.** Machine-transcribed factual numerical fields from the published correction dated 16 April 2026, DOI https://doi.org/10.1093/eurheartj/ehag107 (European Heart Journal 47:2874–2877). Source is publisher-indexed text retrieved 16 Dec 2026; direct page access failed. No image was retrieved or visually verified. Original article DOI https://doi.org/10.1093/eurheartj/ehaf655. Original meta-analysis DOI https://doi.org/10.24911/amem.15-3231.

Protocol amendment erratum: the initial checkpoint incorrectly named Figure 3. The publisher explicitly identifies **Figure 1**, panels C and D. Preserve original amendment; this note corrects that identifier before interpretation.

## Result

Both panels were regridded from months 0,5,10,15,20,25,30 to 0,4,8,12,16,20,24,28. Only months 0 and 20 are common. All four cumulative event counts at month 20 are unchanged. Panel C risk sets are unchanged at month 20. Panel D risk sets change by +11 (1505→1516) and +18 (1438→1456). Baselines unchanged. Corrected C/D risk sets are identical at each new time point within arm. Last displayed event totals at 30 and 28 months cannot be directly compared. No inference about HRs or treatment benefit from these tabulations; no pooling or AllMeta execution. No present error attributed to the meta-analysis. Panel endpoint labels and corrected supplementary anaemia rows still require full source retrieval.

## Reproduction

60 time-point records; 120 numerical risk/event fields (some repeat between panels). Eight series checks and eight common-time comparisons independently executed in Python and JS; matching outputs. Three non-common-time guard cases rejected in JS. Run python check.py and node check.js with figure1.csv. Checks test structure and arithmetic, not source transcription accuracy or clinical validity. HTML is a new unrendered draft; no browser or downloaded-file test claimed. No source images copied, only factual data and DOI links.

## Remaining work

Native registry API inaccessible on this run (https://clinicaltrials.gov/api/v2/studies/NCT05093933). PMC correction and article challenged browser with CAPTCHA. Publisher open failed, indexed correction retrieved. Supplement anaemia rows not recovered; no safety estimate altered. Preserve previous SAE-window findings as provisional. Original protocol/search, supplement, SOCRATES AKI, risk of bias, GRADE, independent human review and contact/dispatch holds remain. No new selection or author contact. Existing live report unchanged.

## Author reuse

Original authors may freely reuse this factual extraction and scripts for their own verification; recheck eligibility, source versions, all inputs and searches, resolve disagreements, retain prior work attribution and disclose AI assistance. Any update needs substantive added value and journal-policy compliance. Correction rather than new publication may be appropriate. No guarantee of publication or human sign-off.
