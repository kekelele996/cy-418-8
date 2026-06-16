from src.services.review_service import get_review, list_risks
from src.constants.risk import RiskLevel
from src.constants.log_templates import LOG_TEMPLATES
from src.utils.logger import logger

def compare_reviews(new_review_id: int, old_review_id: int | None = None) -> dict:
    new_review = get_review(new_review_id)
    if old_review_id is None:
        old_review_id = new_review.get("parent_review_id")
    if old_review_id is None:
        logger.warning(LOG_TEMPLATES["COMPARE_NO_PARENT"].format(review_id=new_review_id))
        return {"new_review": new_review, "old_review": None, "resolved": [], "new": [], "unchanged": list_risks(new_review_id)}

    old_review = get_review(old_review_id)
    new_risks = list_risks(new_review_id)
    old_risks = list_risks(old_review_id)

    old_fingerprints = {item.get("risk_fingerprint", "") for item in old_risks}
    new_fingerprints = {item.get("risk_fingerprint", "") for item in new_risks}

    resolved = [item for item in old_risks if item.get("risk_fingerprint", "") not in new_fingerprints]
    added = [item for item in new_risks if item.get("risk_fingerprint", "") not in old_fingerprints]
    unchanged = [item for item in new_risks if item.get("risk_fingerprint", "") in old_fingerprints]

    logger.info(LOG_TEMPLATES["COMPARE_DONE"].format(
        new_review_id=new_review_id,
        old_review_id=old_review_id,
        resolved_count=len(resolved),
        new_count=len(added),
        unchanged_count=len(unchanged)
    ))

    return {
        "new_review": new_review,
        "old_review": old_review,
        "resolved": resolved,
        "new": added,
        "unchanged": unchanged,
        "summary": {
            "old_risk_level": old_review.get("risk_level"),
            "new_risk_level": new_review.get("risk_level"),
            "resolved_count": len(resolved),
            "new_count": len(added),
            "unchanged_count": len(unchanged)
        }
    }
