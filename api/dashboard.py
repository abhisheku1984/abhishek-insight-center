from fastapi import APIRouter

from services.storage import (
    get_dataset
)

from services.dashboard_engine import generate_dashboard

router = APIRouter()


@router.get("/dashboard/{dataset_id}")
async def dashboard(dataset_id: str):

    df = get_dataset(dataset_id)

    if df is None:

        return {
            "error": "Dataset not found"
        }

    dashboard = generate_dashboard(
        dataset_id,
        df
    )

    return dashboard

