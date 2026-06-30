from fastapi import APIRouter

from api.upload import get_dataset

from services.root_cause_engine import (
    generate_root_cause
)

router = APIRouter()


@router.get(
    "/root-cause/{dataset_id}"
)
def root_cause(
    dataset_id: str
):

    df = get_dataset(dataset_id)

    if df is None:

        return {
            "error":
            "Dataset not found"
        }

    return generate_root_cause(df)
