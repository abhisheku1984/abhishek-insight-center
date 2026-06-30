from fastapi import APIRouter
from services.storage import get_dataset

router = APIRouter(tags=["Trend Analysis"])


@router.get("/trend-analysis/{dataset_id}")
async def trend_analysis(dataset_id: str):
    """
    Generate trend analysis for all numeric columns.
    """

    df = get_dataset(dataset_id)

    if df is None:
        return {
            "error": "Dataset not found"
        }

    numeric_cols = df.select_dtypes(
        include=["number"]
    ).columns.tolist()

    results = []

    for col in numeric_cols:

        try:

            start_value = float(df[col].iloc[0])
            end_value = float(df[col].iloc[-1])

            change = round(
                end_value - start_value,
                2
            )

            if start_value != 0:

                growth_percent = round(
                    (change / start_value) * 100,
                    2
                )

            else:

                growth_percent = 0

            if growth_percent > 5:

                trend = "Increasing"

            elif growth_percent < -5:

                trend = "Decreasing"

            else:

                trend = "Stable"

            results.append({

                "column": col,

                "start_value": start_value,

                "end_value": end_value,

                "change": change,

                "growth_percent": growth_percent,

                "trend": trend

            })

        except Exception:
            continue

    return {
        "trends": results
    }


@router.get("/trend/{dataset_id}")
async def trend_alias(dataset_id: str):
    """
    Backward-compatible endpoint.
    Existing frontend code calling /trend/{id}
    will continue working.
    """
    return await trend_analysis(dataset_id)
