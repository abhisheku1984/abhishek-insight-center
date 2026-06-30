from fastapi import APIRouter

from api.upload import get_dataset
from services.insights_engine import generate_insights

router = APIRouter()


@router.get("/insights/{dataset_id}")
def insights(dataset_id: str):

    df = get_dataset(dataset_id)

    if df is None:
        return {
            "error": "Dataset not found"
        }

    return generate_insights(df)
