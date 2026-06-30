from fastapi import APIRouter, UploadFile, File
import pandas as pd
import os
import uuid

from services.dataset_profiler import understand_dataset
from services.dataset_filter import filter_dataset
from services.storage import save_dataset
from services.storage import get_dataset
from services.storage import datasets

# BACKWARD COMPATIBILITY
datasets = datasets

router = APIRouter()

UPLOAD_FOLDER = "uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...)
):

    dataset_id = str(uuid.uuid4())

    filepath = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(filepath, "wb") as buffer:
        buffer.write(
            await file.read()
        )

    if file.filename.endswith(".csv"):

        df = pd.read_csv(filepath)

    elif file.filename.endswith(".xlsx"):

        df = pd.read_excel(filepath)

    else:

        return {
            "error": "Unsupported file format"
        }

    # ---------------------------------------
    # Build dataset intelligence
    # ---------------------------------------

    profile = understand_dataset(df)

    filtered = filter_dataset(df)

    # ---------------------------------------
    # Save complete dataset package
    # ---------------------------------------

    save_dataset(
        dataset_id,
        df
    )

    return {

        "dataset_id": dataset_id,

        "filename": file.filename,

        "rows": len(df),

        "columns": len(df.columns),

        "column_names": df.columns.tolist(),

        "profile_summary": profile["summary"],

        "preview": (

            df.head(5)

            .fillna("")

            .to_dict(

                orient="records"

            )

        )

    }
from services.storage import get_dataset

