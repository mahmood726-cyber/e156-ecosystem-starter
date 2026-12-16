const rows=[
  [
    "VICTORIA",
    "SAE, primary cutoff",
    826,
    2519,
    876,
    2515,
    "First dose through 14 days after last dose; data cutoff 2019-06-18",
    "https://www.ema.europa.eu/en/documents/assessment-report/verquvo-epar-public-assessment-report_en.pdf#page=116",
    "EMA pp116–117 Table 39; CADTH Table 28; archived Fig 2 matches"
  ],
  [
    "VICTORIA",
    "SAE, final registry",
    852,
    2519,
    897,
    2515,
    "Registry AE report through 2019-09-02; up to ~35 months",
    "https://www.clinicaltrialsregister.eu/ctr-search/trial/2016-000671-25/results",
    "Adverse events section, total affected; arm order placebo then vericiguat"
  ],
  [
    "VICTORIA",
    "Any AE",
    2027,
    2519,
    2036,
    2515,
    "2019-06-18 primary cutoff; first dose through 14 days after last dose (CADTH)",
    "https://www.ncbi.nlm.nih.gov/books/NBK596771/table/tr8269861151140758_ch01_t28/?report=objectonly",
    "Table 28; EU endpoint lines 457–469 matches; archived Fig 3 matches"
  ],
  [
    "VICTORIA",
    "Symptomatic hypotension",
    229,
    2519,
    198,
    2515,
    "Primary analysis; exact window to confirm for this outcome",
    "https://www.ncbi.nlm.nih.gov/books/NBK596771/?report=printable",
    "Table 30, notable harms; EU rounded percentages 9.1/7.9; archived Fig 4 matches"
  ],
  [
    "VICTORIA",
    "Syncope",
    101,
    2519,
    87,
    2515,
    "Primary analysis; exact window to confirm for this outcome",
    "https://www.ncbi.nlm.nih.gov/books/NBK596771/?report=printable",
    "Table 30, notable harms; EU rounded percentages 4.0/3.5; archived Fig 5 matches"
  ],
  [
    "VICTOR",
    "SAE",
    717,
    3049,
    751,
    3049,
    "Safety population; exact AE observation window not established by abstract",
    "https://pubmed.ncbi.nlm.nih.gov/40897189/",
    "Primary trial abstract, archived Fig 2 matches"
  ],
  [
    "VICTOR",
    "Symptomatic hypotension",
    345,
    3049,
    281,
    3049,
    "Safety population; exact AE observation window not established by abstract",
    "https://pubmed.ncbi.nlm.nih.gov/40897189/",
    "Primary trial abstract, archived Fig 4 matches"
  ],
  [
    "SOCRATES-REDUCED",
    "AKI, archived published rows combined",
    11,
    363,
    3,
    92,
    "Published window unresolved; four active arms combined",
    "https://annalsmem.com/files/articles/supplementary/3231/10858/pdf/Supplementary%20Material/show",
    "Figure 7, archived numerical rows; low dose count 5"
  ],
  [
    "SOCRATES-REDUCED",
    "AKI, EMA rows combined",
    9,
    363,
    3,
    92,
    "Regulatory window/definition not fully reconciled; four active arms combined",
    "https://www.ema.europa.eu/en/documents/assessment-report/verquvo-epar-public-assessment-report_en.pdf#page=116",
    "p116 acute renal injury; low dose count 3"
  ],
  [
    "VICTORIA",
    "AKI, EMA any event",
    134,
    2519,
    127,
    2515,
    "Regulatory safety report; endpoint-specific timing to confirm",
    "https://www.ema.europa.eu/en/documents/assessment-report/verquvo-epar-public-assessment-report_en.pdf#page=116",
    "p116 acute renal injury; archived Fig 7 matches"
  ]
];
function calc(a,n,c,m){if(![a,n,c,m].every(Number.isInteger)||a<=0||c<=0||a>=n||c>=m)throw Error("Enter positive integer event counts below positive denominators; boundary cases require a different method.");const p=a/n,q=c/m,rr=p/q,s=Math.sqrt(1/a-1/n+1/c-1/m),d=p-q,t=Math.sqrt(p*(1-p)/n+q*(1-q)/m),z=1.95996398454;return [rr,Math.exp(Math.log(rr)-z*s),Math.exp(Math.log(rr)+z*s),d,d-z*t,d+z*t]}
for(const row of rows) console.log(JSON.stringify({trial:row[0],endpoint:row[1],result:calc(...row.slice(2,6))}));
