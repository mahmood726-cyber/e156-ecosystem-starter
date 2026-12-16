# Outcome-type benchmark replay v9 — HOLD
Human review pending; independent JavaScript implementation, executed on the retrieved saved prediction JSONs, not fresh model inference or native Python execution. Standalone CLI not separately executed. Source commit 1bc768d4d098c727c9866eeff909297c38a3e84c. Compared accuracy, partial accuracy, model and reference unknown counts, and all three F1 scores (undefined absent class treated as zero for comparison only). Reference labels are benchmark annotations, not clinical verification. 

- gpt4: 656 rows, 468 correct, 155 unknown; max absolute discrepancy 1.1102230246251565e-16; shared reference keys/labels true.
- gpt35: 656 rows, 398 correct, 152 unknown; max absolute discrepancy 1.1102230246251565e-16; shared reference keys/labels true.
- mistral7B: 656 rows, 132 correct, 489 unknown; max absolute discrepancy 1.1102230246251565e-16; shared reference keys/labels true.
- gemma7B: 656 rows, 436 correct, 0 unknown; max absolute discrepancy 1.1102230246251565e-16; shared reference keys/labels true.
- olmo7B: 656 rows, 190 correct, 5 unknown; max absolute discrepancy 5.551115123125783e-17; shared reference keys/labels true.
- alpaca13B: 656 rows, 485 correct, 1 unknown; max absolute discrepancy 0; shared reference keys/labels true.
- pmc-llama: 656 rows, 480 correct, 15 unknown; max absolute discrepancy 0; shared reference keys/labels true.
- biomistral: 656 rows, 87 correct, 409 unknown; max absolute discrepancy 0; shared reference keys/labels true.

Failures: [].

Conditional accuracy among answered outputs is a selective metric, not end-to-end accuracy. No paper-level correction or outreach implied. No source article text or original prediction text redistributed. Full native YAML aggregation, continuous numerical metrics, clinical verification and release clearance remain pending. See protocol amendment.
