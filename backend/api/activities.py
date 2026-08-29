from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.dependencies import get_db
from backend.models.entities import Activity
from backend.services.impact_engine import calculate_activity_impact


router = APIRouter(
    prefix="/activities",
    tags=["Activities"],
)


@router.get("/")
def get_activities(
    db: Session = Depends(get_db),
):
    activities = db.query(Activity).all()

    return [
        {
            "id": activity.id,
            "name": activity.name,
            "description": activity.description,
            "process": activity.process.name,
        }
        for activity in activities
    ]


@router.get("/{activity_id}/impact")
def get_activity_impact(
    activity_id: int,
    db: Session = Depends(get_db),
):

    activity = (
        db.query(Activity)
        .filter(Activity.id == activity_id)
        .first()
    )

    if not activity:
        raise HTTPException(
            status_code=404,
            detail="Activity not found",
        )

    impact = calculate_activity_impact(activity)

    opportunity = None

    if activity.ai_opportunities:
        opportunity = max(
            activity.ai_opportunities,
            key=lambda x: x.automation_score or 0,
        )

    impact["ai_opportunity"] = None

    if opportunity:

        impact["ai_opportunity"] = {
            "id": opportunity.id,
            "name": opportunity.name,
            "automation_level": opportunity.automation_level,
            "automation_score": opportunity.automation_score,
            "rationale": opportunity.rationale,
        }

    impact["future_changes"] = [
        {
            "id": change.id,
            "change_type": change.change_type,
            "description": change.description,
            "timeframe": change.timeframe,
        }
        for change in activity.future_changes
    ]

    return impact
    
@router.get("/{activity_id}/cascade")
def get_activity_cascade(
    activity_id: int,
    db: Session = Depends(get_db),
):
    activity = (
        db.query(Activity)
        .filter(Activity.id == activity_id)
        .first()
    )

    if not activity:
        raise HTTPException(
            status_code=404,
            detail="Activity not found",
        )

    return calculate_activity_impact(activity)
