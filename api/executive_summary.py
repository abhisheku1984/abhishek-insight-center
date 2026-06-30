from fastapi import APIRouter

from api.upload import get_dataset

from services.root_cause_engine import (
    generate_root_cause
)

from services.executive_summary_engine import (
    generate_executive_summary
)

router = APIRouter()


@router.get(
    "/executive-summary/{dataset_id}"
)
def executive_summary(
    dataset_id: str
):

    df = get_dataset(
        dataset_id
    )

    if df is None:

        return {
            "error":
            "Dataset not found"
        }

    root_cause = (
        generate_root_cause(df)
    )

    return generate_executive_summary(
        df,
        root_cause=root_cause
    )
