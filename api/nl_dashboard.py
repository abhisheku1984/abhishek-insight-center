from fastapi import APIRouter
from pydantic import BaseModel

from api.upload import get_dataset

from services.nl_dashboard import (
    generate_dashboard_from_question
)

router = APIRouter()


class DashboardQuestion(
    BaseModel
):
    dataset_id: str
    question: str


@router.post(
    "/ask-dashboard"
)
def ask_dashboard(
    request: DashboardQuestion
):

    df = get_dataset(
        request.dataset_id
    )

    if df is None:

        return {
            "error":
            "Dataset not found"
        }

    return generate_dashboard_from_question(
        df,
        request.question
    )
