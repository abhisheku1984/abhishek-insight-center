from io import BytesIO
import traceback

from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from services.storage import (
    get_dataset,
    get_profile,
    get_filtered,
    get_measures,
    get_dimensions,
    get_time_columns
)

from services.kpi_engine import generate_kpis
from services.trend_engine import generate_trends
from services.forecast_engine import generate_forecast
from services.dashboard_engine import generate_dashboard

from services.pdf_export import create_pdf_report

router = APIRouter()


@router.get("/export/pdf/{dataset_id}")
async def export_pdf(dataset_id: str):

    try:

        ####################################################
        # Load Dataset
        ####################################################

        df = get_dataset(dataset_id)

        if df is None:

            return {
                "error": "Dataset not found"
            }

        ####################################################
        # Cached Intelligence
        ####################################################

        profile = get_profile(dataset_id)

        filtered = get_filtered(dataset_id)

        measures = get_measures(dataset_id)

        dimensions = get_dimensions(dataset_id)

        time_columns = get_time_columns(dataset_id)

        ####################################################
        # Dashboard
        ####################################################

        dashboard = generate_dashboard(
            dataset_id,
            df
        )

        ####################################################
        # PDF
        ####################################################

        pdf_bytes = create_pdf_report(

            dataset_name=dataset_id,

            kpis=generate_kpis(df),

            trends=generate_trends(df),

            forecast=generate_forecast(df),

            dashboard=dashboard

        )

        return StreamingResponse(

            BytesIO(pdf_bytes),

            media_type="application/pdf",

            headers={

                "Content-Disposition":
                    f'attachment; filename="{dataset_id}.pdf"',

                "Content-Length":
                    str(len(pdf_bytes))

            }

        )

    except Exception:

        traceback.print_exc()

        return {

            "error": traceback.format_exc()

        }
