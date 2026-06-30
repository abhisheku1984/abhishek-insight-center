from fastapi import APIRouter

from api.upload import get_dataset

from services.question_generator import (
    generate_smart_questions
)

router = APIRouter()


@router.get("/questions/{dataset_id}")
def get_questions(dataset_id: str):

    df = get_dataset(dataset_id)

    if df is None:

        return {
            "questions": []
        }

    questions = generate_smart_questions(df)

    return {
        "questions": questions
    }
