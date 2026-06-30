from fastapi import APIRouter

from api.upload import get_dataset

from services.executive_summary import (
    generate_summary
)

from services.recommendation_engine import (
    generate_recommendations
)

from services.insights_engine import (
    generate_insights
)

from services.pdf_report import (
    create_pdf_report
)

router = APIRouter()


@router.get("/export-pdf/{dataset_id}")
def export_pdf(dataset_id: str):

    df = get_dataset(dataset_id)

    if df is None:
        return {
            "error": "Dataset not loaded. Please upload again."
        }

    summary = generate_summary(df)

    recommendations = str(
        generate_recommendations(df)
    )

    insights = str(
        generate_insights(df)
    )

    pdf_file = create_pdf_report(
        dataset_id,
        summary,
        recommendations,
        insights
    )

    return {
        "pdf": pdf_file
    }
