from fastapi import APIRouter
from fastapi.responses import FileResponse

from api.upload import get_dataset

from services.executive_summary import (
    generate_summary
)

from services.audio_generator import (
    generate_audio
)

router = APIRouter()


@router.get("/audio/{dataset_id}")
def create_audio(dataset_id: str):

    df = get_dataset(dataset_id)

    if df is None:
        return {
            "error": "Dataset not found"
        }

    summary = generate_summary(df)

    audio_file = generate_audio(
        summary
    )

    return FileResponse(
        audio_file,
        media_type="audio/mpeg",
        filename="Executive_Briefing.mp3"
    )
