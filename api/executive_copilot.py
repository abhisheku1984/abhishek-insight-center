from fastapi import APIRouter
from fastapi import HTTPException

from services.storage import datasets

router = APIRouter(
    tags=["Executive Copilot"]
)


@router.post(
    "/executive-copilot/{dataset_id}"
)
async def executive_copilot(
    dataset_id: str,
    payload: dict
):

    if dataset_id not in datasets:
        raise HTTPException(
            status_code=404,
            detail="Dataset not found"
        )

    df = datasets[dataset_id]

    question = payload.get(
        "question",
        ""
    ).lower()

    # SALES ANALYSIS

    if "sales" in question:

        sales_col = next(
            (
                c for c in df.columns
                if "sales" in c.lower()
            ),
            None
        )

        if sales_col:

            total_sales = round(
                float(df[sales_col].sum()),
                2
            )

            avg_sales = round(
                float(df[sales_col].mean()),
                2
            )

            max_sales = round(
                float(df[sales_col].max()),
                2
            )

            return {
                "title": "Sales Analysis",

                "insights": [
                    f"Total Sales = {total_sales:,.2f}",
                    f"Average Sales = {avg_sales:,.2f}",
                    f"Maximum Sale = {max_sales:,.2f}"
                ],

                "recommendation":
                "Focus on high performing segments."
            }

    # PROFIT ANALYSIS

    if "profit" in question:

        if "Profit" in df.columns:

            total_profit = round(
                float(
                    df["Profit"].sum()
                ),
                2
            )

            avg_profit = round(
                float(
                    df["Profit"].mean()
                ),
                2
            )

            return {

                "title": "Profit Analysis",

                "insights": [
                    f"Total Profit = {total_profit:,.2f}",
                    f"Average Profit = {avg_profit:,.2f}"
                ],

                "recommendation":
                "Protect profitable products."
            }

    # TREND

    if "trend" in question:

        return {

            "title":
            "Trend Analysis",

            "insights": [
                "Trend module available"
            ],

            "recommendation":
            "Review trend dashboard."
        }

    # FORECAST

    if "forecast" in question:

        return {

            "title":
            "Forecast Analysis",

            "insights": [
                "Forecast module available"
            ],

            "recommendation":
            "Review future demand."
        }

    return {

        "title":
        "General Query",

        "insights": [
            "Question understood"
        ],

        "recommendation":
        "Please ask about Sales, Profit, Trend or Forecast."
    }
