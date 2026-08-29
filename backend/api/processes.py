from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.dependencies import get_db
from backend.models.entities import Process


router = APIRouter(
    prefix="/processes",
    tags=["Processes"],
)


@router.get("/")
def get_processes(
    db: Session = Depends(get_db),
):
    processes = db.query(Process).all()

    return [
        {
            "id": process.id,
            "name": process.name,
            "description": process.description,
        }
        for process in processes
    ]


@router.get("/{process_id}")
def get_process(
    process_id: int,
    db: Session = Depends(get_db),
):
    process = (
        db.query(Process)
        .filter(Process.id == process_id)
        .first()
    )

    if not process:
        raise HTTPException(
            status_code=404,
            detail="Process not found",
        )

    return {
        "id": process.id,
        "name": process.name,
        "description": process.description,
        "value_chain": process.value_chain.name,
        "activities": [
            {
                "id": activity.id,
                "name": activity.name,
                "description": activity.description,
            }
            for activity in process.activities
        ],
    }


@router.get("/{process_id}/roles")
def get_process_roles(
    process_id: int,
    db: Session = Depends(get_db),
):
    process = (
        db.query(Process)
        .filter(Process.id == process_id)
        .first()
    )

    if not process:
        raise HTTPException(
            status_code=404,
            detail="Process not found",
        )

    roles = {}

    for activity in process.activities:
        for role in activity.roles:
            roles[role.id] = {
                "id": role.id,
                "name": role.name,
                "description": role.description,
            }

    return {
        "process": process.name,
        "roles": list(roles.values()),
    }