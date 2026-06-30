from fastapi import APIRouter, HTTPException
from services.storage import datasets

router = APIRouter(
    tags=["Executive Copilot V2"]
)


@router.post("/executive-copilot-v2/{dataset_id}")
async def executive_copilot_v2(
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

        if " Sales" in df.columns:

            total_sales = round(
                float(df[" Sales"].sum()),
                2
            )

            avg_sales = round(
                float(df[" Sales"].mean()),
                2
            )

            max_sales = round(
                float(df[" Sales"].max()),
                2
            )

            return {
                "analysis_type": "sales",
                "summary": {
                    "total_sales": total_sales,
                    "average_sales": avg_sales,
                    "highest_sale": max_sales
                },
                "executive_insight":
                f"Total sales reached {total_sales:,.2f}. "
                f"Average sales were {avg_sales:,.2f}. "
                f"Highest transaction recorded was {max_sales:,.2f}.",
                "recommendation":
                "Focus on high-performing segments and products."
            }

    # PROFIT ANALYSIS

    if "profit" in question:

        if "Profit" in df.columns:

            total_profit = round(
                float(df["Profit"].sum()),
                2
            )

            avg_profit = round(
                float(df["Profit"].mean()),
                2
            )

            max_profit = round(
                float(df["Profit"].max()),
                2
            )

            return {
                "analysis_type": "profit",
                "summary": {
                    "total_profit": total_profit,
                    "average_profit": avg_profit,
                    "highest_profit": max_profit
                },
                "executive_insight":
                f"Total profit is {total_profit:,.2f}. "
                f"Average profit is {avg_profit:,.2f}.",
                "recommendation":
                "Increase focus on high-margin products."
            }

    # TREND ANALYSIS

    if "trend" in question:

        findings = []

        numeric_cols = df.select_dtypes(
            include=["number"]
        ).columns.tolist()

        for col in numeric_cols:

            start_value = float(
                df[col].iloc[0]
            )

            end_value = float(
                df[col].iloc[-1]
            )

            change = end_value - start_value

            if change > 0:

                findings.append(
                    f"{col} is increasing"
                )

            elif change < 0:

                findings.append(
                    f"{col} is decreasing"
                )

        return {
            "analysis_type": "trend",
            "findings": findings,
            "recommendation":
            "Monitor declining metrics closely."
        }

    # FORECAST

    if "forecast" in question:

        forecasts = []

        numeric_cols = df.select_dtypes(
            include=["number"]
        ).columns.tolist()

        for col in numeric_cols:

            growth = df[col].diff().mean()

            current = float(
                df[col].iloc[-1]
            )

            predicted = round(
                current + growth,
                2
            )

            forecasts.append({
                "metric": col,
                "predicted_value": predicted
            })

        return {
            "analysis_type": "forecast",
            "forecast": forecasts
        }

    # DEFAULT

    return {
        "analysis_type": "general",
        "response":
        "Try asking about sales, profit, trends, or forecast."
    }
