from fastapi import APIRouter, Depends, Query
from src.schemas.review import ReviewCreate
from src.controllers import review_controller
from src.middlewares.auth_middleware import require_auth

router = APIRouter(prefix="/api/reviews", tags=["reviews"])

@router.post("")
def create_review(payload: ReviewCreate, user: dict = Depends(require_auth)):
    return review_controller.create(user, payload.document_id)

@router.get("/{review_id}")
def get_review(review_id: int, user: dict = Depends(require_auth)):
    return review_controller.get(review_id)

@router.get("/{review_id}/risks")
def get_risks(review_id: int, user: dict = Depends(require_auth)):
    return review_controller.risks(review_id)

@router.get("/{review_id}/compare")
def compare_review(review_id: int, old_review_id: int | None = Query(None, description="指定要对比的旧审查ID，不填则自动使用关联的上一版"), user: dict = Depends(require_auth)):
    return review_controller.compare(review_id, old_review_id)

@router.get("/document/{document_id}")
def list_reviews_by_document(document_id: int, user: dict = Depends(require_auth)):
    return review_controller.list_by_document(document_id)

