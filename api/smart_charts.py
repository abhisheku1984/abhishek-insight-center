from fastapi import APIRouter, HTTPException
from services.storage import datasets

router = APIRouter(tags=["Smart Charts"])

@router.get("/smart-charts/{dataset_id}")
async def smart_charts(dataset_id: str):

    if dataset_id not in datasets:
        raise HTTPException(
            status_code=404,
            detail="Dataset not found"
        )

    df = datasets[dataset_id]

    charts = []

    numeric_cols = df.select_dtypes(
        include=["number"]
    ).columns.tolist()

    categorical_cols = df.select_dtypes(
        include=["object"]
    ).columns.tolist()

    if categorical_cols and numeric_cols:

        category = categorical_cols[0]

        for metric in numeric_cols[:5]:

            chart_df = (
                df.groupby(category)[metric]
                .sum()
                .reset_index()
                .head(10)
            )

            charts.append({
                "title": f"{metric} by {category}",
                "chart_type": "bar",
                "dimension": category,
                "measure": metric,
                "data": chart_df.to_dict(
                    orient="records"
                )
            })

    return {
        "charts": charts
    }
