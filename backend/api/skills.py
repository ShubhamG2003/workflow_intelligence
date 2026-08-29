from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.dependencies import get_db
from backend.models.entities import Skill


router = APIRouter(
    prefix="/skills",
    tags=["Skills"],
)


@router.get("/")
def get_skills(
    db: Session = Depends(get_db),
):
    skills = db.query(Skill).all()

    return [
        {
            "id": skill.id,
            "name": skill.name,
            "category": skill.category,
            "description": skill.description,
        }
        for skill in skills
    ]


@router.get("/{skill_id}")
def get_skill(
    skill_id: int,
    db: Session = Depends(get_db),
):
    skill = (
        db.query(Skill)
        .filter(Skill.id == skill_id)
        .first()
    )

    if not skill:
        raise HTTPException(
            status_code=404,
            detail="Skill not found",
        )

    return {
        "id": skill.id,
        "name": skill.name,
        "category": skill.category,
        "description": skill.description,
        "roles": [
            {
                "id": role.id,
                "name": role.name,
            }
            for role in skill.roles
        ],
    }


@router.get("/{skill_id}/roles")
def get_skill_roles(
    skill_id: int,
    db: Session = Depends(get_db),
):
    skill = (
        db.query(Skill)
        .filter(Skill.id == skill_id)
        .first()
    )

    if not skill:
        raise HTTPException(
            status_code=404,
            detail="Skill not found",
        )

    return {
        "skill": skill.name,
        "category": skill.category,
        "roles": [
            {
                "id": role.id,
                "name": role.name,
                "description": role.description,
            }
            for role in skill.roles
        ],
    }