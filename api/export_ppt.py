from fastapi import APIRouter
from fastapi.responses import FileResponse

from services.storage import get_dataset
from services.dashboard_engine import generate_dashboard
from services.forecast_engine import generate_forecast
from services.ppt_generator import build_presentation

router = APIRouter()


@router.get("/export/ppt/{dataset_id}")
async def export_ppt(dataset_id: str):

    ####################################################
    # Load Dataset
    ####################################################

    df = get_dataset(dataset_id)

    if df is None:

        return {
            "error": "Dataset not found"
        }

    ####################################################
    # Generate Dashboard
    ####################################################

    dashboard = generate_dashboard(
        dataset_id,
        df
    )

    ####################################################
    # Forecast
    ####################################################

    forecast = generate_forecast(df)

    ####################################################
    # Build Presentation
    ####################################################

    ppt_path = build_presentation(

        dataset_name=dataset_id,

        dashboard=dashboard,

        forecast=forecast

    )

    ####################################################
    # Download
    ####################################################

    return FileResponse(

        ppt_path,

        media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation",

        filename=f"{dataset_id}.pptx"

    )

