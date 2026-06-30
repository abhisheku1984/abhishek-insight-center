from fastapi import APIRouter

from api.upload import get_dataset

from services.recommendation_engine import (
    generate_recommendations
)

router = APIRouter()


@router.get(
    "/recommendations/{dataset_id}"
)
def recommendations(dataset_id: str):

    df = get_dataset(dataset_id)

    if df is None:

        return {
            "error": "Dataset not found"
        }

    return generate_recommendations(df)
