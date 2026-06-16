from src.services.review_service import get_review, list_risks
from src.services.comparison_service import compare_reviews
from src.utils.formatters import risk_level_text, clause_type_text
from src.constants.log_templates import LOG_TEMPLATES
from src.utils.logger import logger

def _format_risk_list(title: str, items: list[dict]) -> list[str]:
    if not items:
        return [f"{title}：无"]
    lines = [f"{title}（共 {len(items)} 项）："]
    for item in items:
        lines.append(f"  - [{risk_level_text(item['risk_level'])}] {clause_type_text(item['clause_type'])}: {item['description']} / {item['suggestion']}")
    return lines

def export_report(review_id: int) -> str:
    logger.info(LOG_TEMPLATES["REPORT_EXPORT"].format(review_id=review_id))
    review = get_review(review_id)
    risks = list_risks(review_id)
    lines = [f"审查报告 #{review_id}", f"风险等级：{risk_level_text(review['risk_level'])}", review["summary"], ""]
    lines.append("风险清单：")
    for item in risks:
        lines.append(f"- {clause_type_text(item['clause_type'])}: {item['description']} / {item['suggestion']}")
    return "\n".join(lines)

def export_comparison_report(review_id: int, old_review_id: int | None = None) -> str:
    logger.info(LOG_TEMPLATES["REPORT_COMPARE_EXPORT"].format(review_id=review_id, old_review_id=old_review_id or "auto"))
    comparison = compare_reviews(review_id, old_review_id)
    new_review = comparison["new_review"]
    old_review = comparison["old_review"]
    summary = comparison["summary"]

    lines = [
        f"审查对比报告 #{review_id}" + (f" vs #{old_review['id']}" if old_review else "（无历史版本）"),
        "",
        "对比概要：",
        f"  原风险等级：{risk_level_text(summary['old_risk_level']) if summary['old_risk_level'] else '无'}",
        f"  新风险等级：{risk_level_text(summary['new_risk_level'])}",
        f"  已消除风险：{summary['resolved_count']} 项",
        f"  新增风险：{summary['new_count']} 项",
        f"  未变化风险：{summary['unchanged_count']} 项",
        "",
    ]

    lines.extend(_format_risk_list("一、已消除风险（修订后不再存在）", comparison["resolved"]))
    lines.append("")
    lines.extend(_format_risk_list("二、新增风险（修订后新出现）", comparison["new"]))
    lines.append("")
    lines.extend(_format_risk_list("三、未变化风险（仍需关注）", comparison["unchanged"]))
    lines.append("")
    lines.append(f"本次审查结论：{new_review['summary']}")

    return "\n".join(lines)


