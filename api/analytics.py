from fastapi import APIRouter

from api.upload import get_dataset

router = APIRouter()


@router.get("/analytics/{dataset_id}")
def analytics(dataset_id: str):

    df = get_dataset(dataset_id)

    if df is None:
        return {
            "error": "Dataset not found"
        }

    result = {}

    numeric_cols = df.select_dtypes(
        include=["number"]
    ).columns.tolist()

    for col in numeric_cols:

        result[col] = {
            "sum": float(df[col].sum()),
            "average": float(df[col].mean()),
            "max": float(df[col].max()),
            "min": float(df[col].min()),
            "median": float(df[col].median()),
            "std_dev": float(df[col].std())
        }

    return {
        "dataset_id": dataset_id,
        "analytics": result
    }
