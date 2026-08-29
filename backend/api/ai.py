from fastapi import APIRouter, HTTPException

from backend.services.llm_service import (
    generate_explanation,
)


router = APIRouter(
    prefix="/ai",
    tags=["AI"],
)


@router.post("/explain")
def explain_impact(
    analysis: dict,
):

    try:

        explanation = generate_explanation(
            analysis
        )

        return {
            "explanation": explanation
        }

    except Exception as e:

        raise HTTPException(
            status_code=503,
            detail=(
                "Local LLM unavailable: "
                f"{str(e)}"
            ),
        )