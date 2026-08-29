from backend.models.entities import Activity
from backend.services.impact_rules import calculate_skill_impact


def calculate_activity_impact(activity: Activity):

    # --------------------------------------------------
    # AI Opportunity
    # --------------------------------------------------

    opportunity = None

    if activity.ai_opportunities:
        opportunity = max(
            activity.ai_opportunities,
            key=lambda x: x.automation_score or 0
        )

    automation_score = (
        opportunity.automation_score
        if opportunity
        else 0
    )

    # --------------------------------------------------
    # Roles + Skills
    # --------------------------------------------------

    role_impacts = []
    skills_by_id = {}

    for role in activity.roles:

        role_skills = []

        for skill in role.skills:

            skill_data = {
                "id": skill.id,
                "name": skill.name,
                "category": skill.category,
            }

            role_skills.append(skill_data)
            skills_by_id[skill.id] = skill

        # Simple role impact model
        role_score = automation_score

        if role_score >= 0.80:
            impact_level = "HIGH"
        elif role_score >= 0.60:
            impact_level = "MEDIUM"
        else:
            impact_level = "LOW"

        role_impacts.append({
            "id": role.id,
            "name": role.name,
            "impact_score": round(role_score, 2),
            "impact_level": impact_level,
            "skills": role_skills,
        })

    # --------------------------------------------------
    # Skill impact
    # --------------------------------------------------

    skill_impact = {
        "declining": [],
        "stable": [],
        "emerging": [],
    }

    if opportunity:

        skill_impact = calculate_skill_impact(
            list(skills_by_id.values()),
            opportunity.name,
        )

    # --------------------------------------------------
    # Overall impact
    # --------------------------------------------------

    if automation_score >= 0.80:
        impact_level = "HIGH"
    elif automation_score >= 0.60:
        impact_level = "MEDIUM"
    else:
        impact_level = "LOW"

    # --------------------------------------------------
    # Final response
    # --------------------------------------------------

    return {
        "activity": {
            "id": activity.id,
            "name": activity.name,
            "description": activity.description,
        },

        "process": {
            "id": activity.process.id,
            "name": activity.process.name,
        },

        "ai_opportunity": (
            {
                "id": opportunity.id,
                "name": opportunity.name,
                "automation_level": opportunity.automation_level,
                "automation_score": automation_score,
                "rationale": opportunity.rationale,
            }
            if opportunity
            else None
        ),

        "overall_impact": {
            "level": impact_level,
            "score": round(automation_score, 2),
        },

        "affected_roles": role_impacts,

        "affected_skills": [
            {
                "id": skill.id,
                "name": skill.name,
                "category": skill.category,
            }
            for skill in skills_by_id.values()
        ],

        "skill_changes": skill_impact,

        "future_changes": [
            {
                "id": change.id,
                "change_type": change.change_type,
                "description": change.description,
                "timeframe": change.timeframe,
            }
            for change in activity.future_changes
        ],
    }
