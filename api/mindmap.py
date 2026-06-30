from fastapi import APIRouter

from api.upload import get_dataset

from services.executive_summary import (
    generate_summary
)

from services.mindmap_generator import (
    generate_mindmap
)

router = APIRouter()


@router.get(
    "/mindmap/{dataset_id}"
)
def create_mindmap(
    dataset_id: str
):

    df = get_dataset(dataset_id)

    if df is None:

        return {
            "error": "Dataset not found"
        }

    summary = generate_summary(df)

    image_path = generate_mindmap(
        summary
    )

    return {
        "mindmap": image_path
    }
