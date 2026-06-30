from fastapi import APIRouter

from api.upload import get_dataset

from services.kpi_engine import (
    generate_kpis
)

from services.trend_engine import (
    generate_trends
)

from services.executive_summary import (
    generate_summary
)

from services.recommendation_engine import (
    generate_recommendations
)

router = APIRouter()


@router.get(
    "/copilot/{dataset_id}"
)
def copilot_dashboard(
    dataset_id: str
):

    df = get_dataset(dataset_id)

    if df is None:
        return {
            "error": "Dataset not found"
        }

    return {

        "summary":
            generate_summary(df),

        "kpis":
            generate_kpis(df),

        "trends":
            generate_trends(df),

        "recommendations":
            generate_recommendations(df)
    }
