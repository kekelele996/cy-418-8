from src.services.risk_engine import scan_text
from src.constants.risk import RiskLevel
from src.constants.messages import MESSAGES
from src.constants.log_templates import LOG_TEMPLATES
from src.utils.logger import logger

def _find_last_review_for_document(document_id: int) -> int | None:
    logger.info(LOG_TEMPLATES["REVIEW_FIND_LAST"].format(document_id=document_id))
    return None

def create_review(user: dict, document_id: int) -> dict:
    logger.info(LOG_TEMPLATES["REVIEW_CREATE"].format(document_id=document_id, role=user.get("role", "user")))
    parent_review_id = _find_last_review_for_document(document_id)
    risks = scan_text("付款逾期需要承担违约责任，知识产权归属需明确。")
    highest = RiskLevel.HIGH if any(item["risk_level"] == RiskLevel.HIGH for item in risks) else risks[0]["risk_level"]
    logger.info(LOG_TEMPLATES["REVIEW_DONE"].format(id=1, risk_level=highest.value))
    result = {"id": 1, "document_id": document_id, "risk_level": highest, "summary": MESSAGES["risk_found"]}
    if parent_review_id is not None:
        result["parent_review_id"] = parent_review_id
        logger.info(LOG_TEMPLATES["REVIEW_LINK_PARENT"].format(new_id=1, parent_id=parent_review_id))
    return result

def get_review(review_id: int) -> dict:
    return {"id": review_id, "document_id": 1, "risk_level": RiskLevel.HIGH, "summary": "付款和违约条款需重点复核", "parent_review_id": None}

def list_risks(review_id: int) -> list[dict]:
    logger.info(LOG_TEMPLATES["RISK_ITEM_FILTER"].format(review_task_id=review_id, clause_type="all", risk_level="all"))
    return scan_text("付款逾期需要承担违约责任，知识产权归属需明确。")

def list_reviews_by_document(document_id: int) -> list[dict]:
    logger.info(LOG_TEMPLATES["REVIEW_LIST_BY_DOC"].format(document_id=document_id))
    return [
        {"id": 1, "document_id": document_id, "risk_level": RiskLevel.HIGH, "summary": "付款和违约条款需重点复核", "parent_review_id": None, "created_at": "2025-01-01 10:00"},
        {"id": 2, "document_id": document_id, "risk_level": RiskLevel.MEDIUM, "summary": "部分风险已修复", "parent_review_id": 1, "created_at": "2025-01-02 14:30"}
    ]


