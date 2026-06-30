from fastapi import APIRouter
from pydantic import BaseModel

from api.upload import get_dataset
from services.chat_engine import process_chat_query

router = APIRouter()


# ==========================================================
# REQUEST MODEL
# ==========================================================

class ChatRequest(BaseModel):
    question: str


# ==========================================================
# CHAT ENDPOINT
# ==========================================================

@router.post("/chat/{dataset_id}")
def chat(dataset_id: str, request: ChatRequest):

    """
    AI Conversational BI Endpoint

    Processing Pipeline

        Upload Dataset
              │
              ▼
        Query Understanding
              │
              ▼
      ┌─────────────────────┐
      │ KPI Engine          │
      │ Ranking Engine      │
      │ Aggregation Engine  │
      │ Trend Engine        │
      │ Forecast Engine     │
      │ Ollama AI           │
      └─────────────────────┘
              │
              ▼
      JSON Response

    Response Format

    {
        "answer": "...",
        "chart": {
            "chart_type": "...",
            "measure": "...",
            "dimension": "...",
            "data": [...]
        }
    }
    """

    # =====================================================
    # LOAD DATASET
    # =====================================================

    df = get_dataset(dataset_id)

    if df is None:

        return {

            "success": False,

            "dataset_id": dataset_id,

            "question": request.question,

            "answer": "Dataset not found. Please upload the dataset again.",

            "chart": None

        }

    # =====================================================
    # PROCESS CHAT QUERY
    # =====================================================

    try:

        print("=" * 80)
        print("[CHAT REQUEST]")
        print(f"Dataset : {dataset_id}")
        print(f"Question : {request.question}")
        print("=" * 80)

        result = process_chat_query(

            dataset_id,

            df,

            request.question

        )

        # -------------------------------------------------
        # Safety
        # -------------------------------------------------

        if not isinstance(result, dict):

            return {

                "success": False,

                "dataset_id": dataset_id,

                "question": request.question,

                "answer": "Unexpected response returned by chat engine.",

                "chart": None

            }

        # -------------------------------------------------
        # Ensure Required Keys
        # -------------------------------------------------

        answer = result.get(

            "answer",

            "No answer generated."

        )

        chart = result.get(

            "chart",

            None

        )

        response = {

            "success": True,

            "dataset_id": dataset_id,

            "question": request.question,

            "answer": answer,

            "chart": chart

        }

        print("[CHAT RESPONSE]")
        print(response)
        print("=" * 80)

        return response

    except Exception as e:

        print("=" * 80)
        print("[CHAT ERROR]")
        print(str(e))
        print("=" * 80)

        return {

            "success": False,

            "dataset_id": dataset_id,

            "question": request.question,

            "answer": f"Chat processing failed: {str(e)}",

            "chart": None

        }
    