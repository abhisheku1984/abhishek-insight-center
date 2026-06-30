from fastapi import APIRouter
from fastapi.responses import FileResponse

from api.upload import get_dataset

from services.executive_summary import (
    generate_summary
)

from services.ppt_generator import (
    create_presentation
)

from services.chart_generator import (
    generate_chart
)

router = APIRouter()


@router.get(
    "/presentation/{dataset_id}"
)
def presentation(
        dataset_id: str
):

    df = get_dataset(
        dataset_id
    )

    if df is None:

        return {
            "error":
            "Dataset not found"
        }

    summary = generate_summary(
        df
    )

    chart_file = generate_chart(
        df
    )

    insights = []

    numeric_cols = (
        df.select_dtypes(
            include=["number"]
        )
        .columns
        .tolist()
    )

    for col in numeric_cols:

        insights.append(
            f"{col} average = "
            f"{round(df[col].mean(),2)}"
        )

    recommendations = [
        "Focus on top-performing metrics",
        "Improve operational efficiency",
        "Monitor KPIs weekly",
        "Reduce process variation"
    ]

    ppt_file = create_presentation(
        summary=summary,
        insights=insights,
        recommendations=recommendations,
        chart_path=chart_file
    )

    return FileResponse(
        ppt_file,
        filename=
        "AI_Executive_Report.pptx"
    )
