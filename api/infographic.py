from fastapi import APIRouter

from api.upload import get_dataset

from services.executive_summary import (
    generate_summary
)

from services.infographic_generator import (
    generate_infographic
)

router = APIRouter()


@router.get(
    "/infographic/{dataset_id}"
)
def create_infographic(
    dataset_id: str
):

    df = get_dataset(dataset_id)

    if df is None:

        return {
            "error": "Dataset not found"
        }

    summary = generate_summary(df)

    image_path = generate_infographic(
        summary
    )

    return {
        "image": image_path
    }
