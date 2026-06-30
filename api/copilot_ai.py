from fastapi import APIRouter

from api.upload import get_dataset

from services.executive_summary import (
    generate_summary
)

from services.kpi_engine import (
    generate_kpis
)

from services.trend_engine import (
    generate_trends
)

from services.recommendation_engine import (
    generate_recommendations
)

from services.copilot_ai import (
    generate_business_analysis
)

router = APIRouter()


@router.get(
    "/copilot-ai/{dataset_id}"
)
def copilot_ai(dataset_id: str):

    df = get_dataset(dataset_id)

    if df is None:
        return {
            "error": "Dataset not found"
        }

    summary = generate_summary(df)

    kpis = generate_kpis(df)

    trends = generate_trends(df)

    recommendations = generate_recommendations(df)

    ai_analysis = generate_business_analysis(
        summary,
        kpis,
        trends,
        recommendations
    )

    return {
        "analysis": ai_analysis
    }
