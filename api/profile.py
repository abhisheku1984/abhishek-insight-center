from fastapi import APIRouter

from api.upload import get_dataset
from services.data_profiler import profile_dataset
from services.domain_detector import detect_domain

router = APIRouter()


@router.get("/profile/{dataset_id}")
def profile(dataset_id: str):

    df = get_dataset(dataset_id)

    if df is None:
        return {
            "error": "Dataset not found"
        }

    profile = profile_dataset(df)

    domain_info = detect_domain(df)

    return {
        "dataset_id": dataset_id,
        "profile": profile,
        "domain": domain_info
    }

