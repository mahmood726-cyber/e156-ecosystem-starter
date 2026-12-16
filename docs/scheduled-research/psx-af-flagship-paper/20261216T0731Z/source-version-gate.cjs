function gate(previous,current){
 if(!previous||!current||!previous.sourceId||previous.sourceId!==current.sourceId) return "HOLD_SOURCE_ID";
 if(!previous.version||!current.version||!current.checkedAt||current.correctionSearch!=="checked"||current.supplements!=="checked"||current.history!=="checked") return "HOLD_VERSION_CHECK";
 if(!previous.valueFingerprint||!current.valueFingerprint||!previous.byteHash||!current.byteHash) return "HOLD_PROVENANCE";
 if(previous.valueFingerprint!==current.valueFingerprint) return current.correctionConfirmed===true?"RESOLVED_HISTORICAL_REVIEW_REQUIRED":"HOLD_CHANGED_VALUE";
 if(previous.byteHash!==current.byteHash||previous.version!==current.version) return "HOLD_CHANGED_SOURCE_REVIEW_REQUIRED";
 return "SOURCE_MATCH_REVIEW_REQUIRED";
}
module.exports={gate};
