from typing import Dict, List


# ============================================================
# Skill classifications
# ============================================================

DECLINING_SKILLS = {
    "Excel",
    "Reporting",
}

EMERGING_SKILLS = {
    "AI-assisted Analytics",
    "AI Monitoring",
    "AI Governance",
}

CRITICAL_DOMAIN_SKILLS = {
    "Payroll Rules",
    "Tax Compliance",
    "Regulatory Knowledge",
}

ANALYTICAL_SKILLS = {
    "SQL",
    "Data Analysis",
    "Data Validation",
    "Data Quality",
    "Exception Management",
}

BUSINESS_SKILLS = {
    "Process Optimization",
}


# ============================================================
# Opportunity → impact rules
# ============================================================

OPPORTUNITY_RULES = {

    "Automated Report Generation": {
        "decline": {
            "Reporting",
            "Excel",
        },
        "increase": {
            "AI-assisted Analytics",
            "AI Monitoring",
        },
        "stable": {
            "SQL",
            "Data Analysis",
        },
    },

    "AI Anomaly Detection": {
        "decline": {
            "Data Validation",
        },
        "increase": {
            "AI-assisted Analytics",
            "AI Monitoring",
            "Data Analysis",
        },
        "stable": {
            "Exception Management",
            "Data Quality",
        },
    },

    "Automated Data Validation": {
        "decline": {
            "Data Validation",
        },
        "increase": {
            "AI Monitoring",
            "Data Quality",
        },
        "stable": {
            "Data Analysis",
        },
    },

    "AI-assisted Exception Investigation": {
        "decline": set(),
        "increase": {
            "AI-assisted Analytics",
            "Data Analysis",
        },
        "stable": {
            "Exception Management",
            "Payroll Rules",
            "Data Validation",
        },
    },

    "AI-assisted Workforce Analytics": {
        "decline": {
            "Reporting",
        },
        "increase": {
            "AI-assisted Analytics",
            "Data Analysis",
        },
        "stable": {
            "SQL",
            "Data Quality",
        },
    },

    "AI-assisted Regulatory Reporting": {
        "decline": {
            "Reporting",
            "Excel",
        },
        "increase": {
            "AI Governance",
            "AI Monitoring",
        },
        "stable": {
            "Tax Compliance",
            "Regulatory Knowledge",
            "Payroll Rules",
        },
    },
}


# ============================================================
# Helper
# ============================================================

def classify_skill(
    skill_name: str,
    rule: Dict[str, set],
) -> str:

    if skill_name in rule["decline"]:
        return "DECLINING"

    if skill_name in rule["increase"]:
        return "EMERGING"

    if skill_name in rule["stable"]:
        return "STABLE"

    # Domain skills should not automatically disappear
    if skill_name in CRITICAL_DOMAIN_SKILLS:
        return "CRITICAL"

    # Analytical skills generally shift rather than disappear
    if skill_name in ANALYTICAL_SKILLS:
        return "STABLE"

    if skill_name in BUSINESS_SKILLS:
        return "STABLE"

    return "STABLE"


# ============================================================
# Main rule engine
# ============================================================

def calculate_skill_impact(
    skills: List,
    opportunity_name: str,
) -> Dict:

    rule = OPPORTUNITY_RULES.get(opportunity_name)

    if not rule:

        return {
            "declining": [],
            "stable": [
                {
                    "id": skill.id,
                    "name": skill.name,
                    "category": skill.category,
                    "reason": "No specific automation rule defined.",
                }
                for skill in skills
            ],
            "emerging": [],
        }

    declining = []
    stable = []
    emerging = []

    for skill in skills:

        classification = classify_skill(
            skill.name,
            rule,
        )

        item = {
            "id": skill.id,
            "name": skill.name,
            "category": skill.category,
        }

        if classification == "DECLINING":

            item["reason"] = (
                "Manual effort associated with this skill "
                "is likely to decrease as the activity becomes "
                "more automated."
            )

            declining.append(item)

        elif classification == "EMERGING":

            item["reason"] = (
                "Demand for this capability is likely to increase "
                "as AI becomes part of the workflow."
            )

            emerging.append(item)

        else:

            if classification == "CRITICAL":
                item["reason"] = (
                    "This domain capability remains important "
                    "because automation does not remove the need "
                    "for business and regulatory judgment."
                )

            else:
                item["reason"] = (
                    "The skill remains relevant, although the "
                    "nature of the work may change."
                )

            stable.append(item)

    return {
        "declining": declining,
        "stable": stable,
        "emerging": emerging,
    }