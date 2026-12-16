// Generic PSX gate; not a clearance authority.
export function assessGate(record) {
  const required = ["suppressionRegisterComplete","allAuthorsChecked","historicalMailComplete","crossCampaignDedupComplete","protocolTimestamped"];
  const reasons = required.filter(k => record?.[k] !== true);
  if (record?.suppressed !== false) reasons.push("suppressionUnknownOrPresent");
  if (record?.duplicate !== false) reasons.push("duplicateUnknownOrPresent");
  return { eligibleForManualSelection: reasons.length === 0, reasons, releaseAuthorized: false };
}
