from fastapi import APIRouter, HTTPException
from services.storage import datasets

router = APIRouter(tags=["NL Dashboard Builder"])

@router.post("/build-dashboard/{dataset_id}")
async def build_dashboard(
    dataset_id: str,
    payload: dict
):
    if dataset_id not in datasets:
        raise HTTPException(
            status_code=404,
            detail="Dataset not found"
        )

    df = datasets[dataset_id]

    prompt = payload.get(
        "prompt",
        ""
    ).lower()

    numeric_cols = df.select_dtypes(
        include=["number"]
    ).columns.tolist()

    dimension_cols = [
        c for c in df.columns
        if c not in numeric_cols
    ]

    measure = (
        numeric_cols[0]
        if numeric_cols
        else None
    )

    dimension = (
        dimension_cols[0]
        if dimension_cols
        else None
    )

    for col in numeric_cols:
        if col.lower() in prompt:
            measure = col

    for col in dimension_cols:
        if col.lower() in prompt:
            dimension = col

    if not measure or not dimension:
        return {
            "error":
            "Unable to determine chart"
        }

    chart_df = (
        df.groupby(dimension)[measure]
        .sum()
        .reset_index()
        .head(20)
    )

    return {
        "title":
        f"{measure} by {dimension}",

        "chart_type":
        "bar",

        "dimension":
        dimension,

        "measure":
        measure,

        "data":
        chart_df.to_dict(
            orient="records"
        )
    }
