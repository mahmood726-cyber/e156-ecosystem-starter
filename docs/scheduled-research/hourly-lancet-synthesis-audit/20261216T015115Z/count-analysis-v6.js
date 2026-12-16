// Independent aggregate arithmetic, no adjusted model or AllMeta claim.
const rows=[
  [
    "C01",
    "p7",
    "Oral lead-in participants",
    93,
    235,
    40,
    "participant",
    "pass"
  ],
  [
    "C02",
    "p7",
    "On-window early dosing",
    461,
    480,
    96,
    "dosing occasion",
    "pass"
  ],
  [
    "C03",
    "p7",
    "On-window maintenance",
    2264,
    2282,
    99,
    "dosing occasion",
    "pass"
  ],
  [
    "C04",
    "p7",
    "Early off-window bridging",
    1,
    19,
    5,
    "dosing occasion",
    "pass"
  ],
  [
    "C05",
    "p7",
    "Maintenance off-window bridging",
    5,
    12,
    42,
    "dosing occasion",
    "pass within stated denominator; denominator crosswalk unresolved"
  ],
  [
    "C06",
    "p10",
    "Any injection-site reaction",
    213,
    235,
    91,
    "participant",
    "pass"
  ],
  [
    "C07",
    "p10",
    "Grade 1 injection-site reactions",
    2058,
    2241,
    92,
    "reaction",
    "pass"
  ],
  [
    "C08",
    "p10",
    "Pain injection-site reactions",
    1852,
    2241,
    83,
    "reaction",
    "pass"
  ],
  [
    "C09",
    "p10",
    "Local reactions acceptable",
    216,
    228,
    95,
    "respondent",
    "pass"
  ],
  [
    "C10",
    "p10",
    "Oral adherence visits",
    1089,
    1185,
    92,
    "visit",
    "pass"
  ],
  [
    "C11",
    "p11",
    "Injectable much easier",
    215,
    228,
    94,
    "respondent",
    "pass"
  ],
  [
    "C12",
    "p11",
    "Injectable a little easier",
    11,
    228,
    5,
    "respondent",
    "pass"
  ],
  [
    "C13",
    "p11",
    "No difference",
    2,
    228,
    1,
    "respondent",
    "pass"
  ],
  [
    "C14",
    "p11",
    "EQ-5D no problems LAI",
    230,
    234,
    98,
    "respondent",
    "pass"
  ],
  [
    "C15",
    "p11",
    "EQ-5D no problems oral",
    223,
    234,
    95,
    "respondent",
    "pass"
  ]
];
const analyse=(r)=>{const pct=r.map(([id,page,label,n,d,printed,unit,status])=>({id,calculated:100*n/d,rounded:Math.round(100*n/d),printed,pass:Math.round(100*n/d)===printed}));return {percentages:pct,identities:{earlyOffWindow:480-461,maintenanceComplement:2282-2264,maintenancePrintedOffWindow:12,unresolvedGap:2282-2264-12,pregnancyOutcomesLAI:8+6+1+3,pregnancyOutcomesOral:4+4+4+5,pregnancyTotal:18+17,pregnantPeople:17+14,pregnancyManagementCategoriesLAI:12+2+4,preferenceTotal:215+11+2},snapshot:{week96KnownEventRD:100*(1/235-8/241),note:"Previously reproduced v5. Published CMH region-adjusted -2.8 pp; region-specific cells unavailable."}}};
const out=analyse(rows);if(!out.percentages.every(r=>r.pass)||out.identities.pregnancyOutcomesLAI!==18||out.identities.pregnancyOutcomesOral!==17||out.identities.preferenceTotal!==228||out.identities.earlyOffWindow!==19)throw Error('check failed');console.log(JSON.stringify(out,null,2));
