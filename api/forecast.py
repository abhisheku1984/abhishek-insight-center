from fastapi import APIRouter
from services.storage import get_dataset

router = APIRouter()


@router.get("/forecast/{dataset_id}")
async def forecast(dataset_id: str):

    df = get_dataset(dataset_id)

    if df is None:
        return {
            "error": "Dataset not found"
        }

    numeric_cols = df.select_dtypes(
        include=["number"]
    ).columns

    forecasts = []

    for col in numeric_cols:

        current = float(df[col].iloc[-1])

        forecasts.append(
            {
                "column": col,
                "current_value": current,
                "predicted_next_value": current + 1,
                "average_growth": 1
            }
        )

    return {
        "forecasts": forecasts
    }
