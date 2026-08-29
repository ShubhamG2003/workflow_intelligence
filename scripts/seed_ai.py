from backend.database import SessionLocal
from backend.models.entities import (
    Activity,
    AIOpportunity,
    FutureChange,
)


AI_OPPORTUNITIES = [
    {
        "activity": "Generate Payroll Reports",
        "opportunity": "Automated Report Generation",
        "automation_level": "HIGH",
        "automation_score": 0.90,
        "rationale": (
            "Payroll reports are structured, repetitive and "
            "largely rules-driven. AI and automation can "
            "retrieve data, generate standard reports and "
            "produce natural-language summaries."
        ),
        "future_change": {
            "change_type": "SKILL_SHIFT",
            "description": (
                "Manual report preparation is expected to decline "
                "while analytical interpretation and AI-assisted "
                "report review become more important."
            ),
            "timeframe": "1-3 years",
        },
    },
    {
        "activity": "Identify Payroll Anomalies",
        "opportunity": "AI Anomaly Detection",
        "automation_level": "HIGH",
        "automation_score": 0.85,
        "rationale": (
            "Historical payroll data can be analyzed using "
            "statistical and machine-learning techniques to "
            "identify unusual patterns and potential errors."
        ),
        "future_change": {
            "change_type": "TASK_AUGMENTATION",
            "description": (
                "Analysts are likely to spend less time manually "
                "searching for anomalies and more time investigating "
                "AI-generated alerts."
            ),
            "timeframe": "1-3 years",
        },
    },
    {
        "activity": "Check Employee Data Completeness",
        "opportunity": "Automated Data Validation",
        "automation_level": "HIGH",
        "automation_score": 0.85,
        "rationale": (
            "Completeness checks are repetitive and rule-based. "
            "Automated validation can identify missing fields "
            "before records enter downstream processes."
        ),
        "future_change": {
            "change_type": "AUTOMATION",
            "description": (
                "Manual completeness checks are likely to decrease "
                "as automated validation becomes embedded in "
                "employee data workflows."
            ),
            "timeframe": "0-2 years",
        },
    },
    {
        "activity": "Investigate Payroll Discrepancies",
        "opportunity": "AI-assisted Exception Investigation",
        "automation_level": "MEDIUM",
        "automation_score": 0.65,
        "rationale": (
            "AI can compare payroll results, identify likely "
            "root causes and surface relevant records, while "
            "human experts remain responsible for final decisions."
        ),
        "future_change": {
            "change_type": "TASK_AUGMENTATION",
            "description": (
                "The role is likely to shift from manually searching "
                "for discrepancies toward reviewing AI-generated "
                "explanations and resolving complex exceptions."
            ),
            "timeframe": "1-3 years",
        },
    },
    {
        "activity": "Analyze Payroll Trends",
        "opportunity": "AI-assisted Workforce Analytics",
        "automation_level": "HIGH",
        "automation_score": 0.80,
        "rationale": (
            "AI can accelerate trend detection, segmentation and "
            "natural-language interpretation of payroll datasets."
        ),
        "future_change": {
            "change_type": "SKILL_SHIFT",
            "description": (
                "Analysts are likely to spend less time producing "
                "descriptive analysis and more time interpreting "
                "AI-generated insights."
            ),
            "timeframe": "1-3 years",
        },
    },
    {
        "activity": "Prepare Regulatory Report",
        "opportunity": "AI-assisted Regulatory Reporting",
        "automation_level": "MEDIUM",
        "automation_score": 0.70,
        "rationale": (
            "AI can assist with data preparation, validation and "
            "drafting of standardized regulatory reports, while "
            "human review remains important because of compliance risk."
        ),
        "future_change": {
            "change_type": "TASK_AUGMENTATION",
            "description": (
                "Compliance specialists may increasingly review "
                "AI-prepared reports rather than manually preparing "
                "every reporting component."
            ),
            "timeframe": "1-3 years",
        },
    },
]


def seed_ai():

    db = SessionLocal()

    try:

        for item in AI_OPPORTUNITIES:

            activity = (
                db.query(Activity)
                .filter(
                    Activity.name == item["activity"]
                )
                .first()
            )

            if not activity:
                print(
                    f"Activity not found: {item['activity']}"
                )
                continue

            # -------------------------
            # AI Opportunity
            # -------------------------

            opportunity = (
                db.query(AIOpportunity)
                .filter(
                    AIOpportunity.activity_id == activity.id,
                    AIOpportunity.name == item["opportunity"],
                )
                .first()
            )

            if not opportunity:

                opportunity = AIOpportunity(
                    name=item["opportunity"],
                    description=(
                        f"AI opportunity for "
                        f"{activity.name}."
                    ),
                    automation_level=item["automation_level"],
                    automation_score=item["automation_score"],
                    rationale=item["rationale"],
                    activity_id=activity.id,
                )

                db.add(opportunity)

            # -------------------------
            # Future Change
            # -------------------------

            future = item["future_change"]

            existing_future = (
                db.query(FutureChange)
                .filter(
                    FutureChange.activity_id == activity.id,
                    FutureChange.change_type
                    == future["change_type"],
                )
                .first()
            )

            if not existing_future:

                existing_future = FutureChange(
                    change_type=future["change_type"],
                    description=future["description"],
                    timeframe=future["timeframe"],
                    activity_id=activity.id,
                )

                db.add(existing_future)

        db.commit()

        print("AI opportunities seeded successfully.")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_ai()