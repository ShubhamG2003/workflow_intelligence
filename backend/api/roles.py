from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.dependencies import get_db
from backend.models.entities import Role


router = APIRouter(
    prefix="/roles",
    tags=["Roles"],
)


@router.get("/")
def get_roles(
    db: Session = Depends(get_db),
):
    roles = db.query(Role).all()

    return [
        {
            "id": role.id,
            "name": role.name,
            "description": role.description,
        }
        for role in roles
    ]


@router.get("/{role_id}")
def get_role(
    role_id: int,
    db: Session = Depends(get_db),
):
    role = (
        db.query(Role)
        .filter(Role.id == role_id)
        .first()
    )

    if not role:
        raise HTTPException(
            status_code=404,
            detail="Role not found",
        )

    return {
        "id": role.id,
        "name": role.name,
        "description": role.description,
        "skills": [
            {
                "id": skill.id,
                "name": skill.name,
                "category": skill.category,
            }
            for skill in role.skills
        ],
    }


@router.get("/{role_id}/processes")
def get_role_processes(
    role_id: int,
    db: Session = Depends(get_db),
):
    role = (
        db.query(Role)
        .filter(Role.id == role_id)
        .first()
    )

    if not role:
        raise HTTPException(
            status_code=404,
            detail="Role not found",
        )

    processes = {}

    for activity in role.activities:
        process = activity.process

        processes[process.id] = {
            "id": process.id,
            "name": process.name,
            "description": process.description,
        }

    return {
        "role": role.name,
        "processes": list(processes.values()),
    }


@router.get("/{role_id}/skills")
def get_role_skills(
    role_id: int,
    db: Session = Depends(get_db),
):
    role = (
        db.query(Role)
        .filter(Role.id == role_id)
        .first()
    )

    if not role:
        raise HTTPException(
            status_code=404,
            detail="Role not found",
        )

    return {
        "role": role.name,
        "skills": [
            {
                "id": skill.id,
                "name": skill.name,
                "category": skill.category,
                "description": skill.description,
            }
            for skill in role.skills
        ],
    }