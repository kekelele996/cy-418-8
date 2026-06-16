from fastapi import APIRouter, Depends, Response, Query
from src.controllers.report_controller import export, export_comparison
from src.middlewares.auth_middleware import require_auth

router = APIRouter(prefix="/api/reports", tags=["reports"])

@router.get("/{review_id}/export")
def export_report(review_id: int, user: dict = Depends(require_auth)):
    return Response(export(review_id), media_type="text/plain; charset=utf-8")

@router.get("/{review_id}/export-comparison")
def export_report_comparison(review_id: int, old_review_id: int | None = Query(None, description="指定要对比的旧审查ID，不填则自动使用关联的上一版"), user: dict = Depends(require_auth)):
    return Response(export_comparison(review_id, old_review_id), media_type="text/plain; charset=utf-8")

