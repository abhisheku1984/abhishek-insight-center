from fastapi import APIRouter

from services.storage import (
    get_dataset,
    get_profile,
    get_filtered,
    get_measures
)

router = APIRouter()


@router.get("/kpis/{dataset_id}")
async def generate_kpis(dataset_id: str):

    df = get_dataset(dataset_id)

    if df is None:

        return {
            "error": "Dataset not found"
        }

    profile = get_profile(dataset_id)

    filtered = get_filtered(dataset_id)

    measures = get_measures(dataset_id)

    numeric_columns = measures

    kpis = []

    for col in numeric_columns:

        kpis.append(
            {
                "metric": col,
                "sum": float(df[col].sum()),
                "average": float(df[col].mean()),
                "max": float(df[col].max()),
                "min": float(df[col].min())
            }
        )

    return {
        "kpis": kpis
    }
