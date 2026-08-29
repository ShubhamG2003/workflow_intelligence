from backend.database import SessionLocal
from backend.models.entities import (
    Industry,
    ValueChain,
    Process,
    Activity,
    Role,
    Skill,
    AIOpportunity,
    FutureChange,
)


def seed_database():

    db = SessionLocal()

    try:

        # -------------------------
        # Industry
        # -------------------------

        industry = Industry(
            name="Human Resources & Payroll Operations",
            description=(
                "Enterprise processes involved in employee data, "
                "payroll processing, compliance and reporting."
            ),
        )

        db.add(industry)
        db.flush()

        # -------------------------
        # Value Chains
        # -------------------------

        payroll_vc = ValueChain(
            name="Payroll Processing",
            description=(
                "Activities required to validate, calculate, "
                "reconcile and report employee payroll."
            ),
            industry_id=industry.id,
        )

        db.add(payroll_vc)
        db.flush()

        # -------------------------
        # Process
        # -------------------------

        validation_process = Process(
            name="Payroll Input Validation",
            description=(
                "Validate employee payroll inputs before "
                "payroll calculation."
            ),
            value_chain_id=payroll_vc.id,
        )

        reporting_process = Process(
            name="Payroll Reporting",
            description=(
                "Generate and distribute payroll reports "
                "for operational and management use."
            ),
            value_chain_id=payroll_vc.id,
        )

        db.add_all([
            validation_process,
            reporting_process,
        ])

        db.flush()

        # -------------------------
        # Activities
        # -------------------------

        validate_employee_data = Activity(
            name="Validate Employee Data",
            description=(
                "Check employee payroll records for missing, "
                "invalid or inconsistent information."
            ),
            process_id=validation_process.id,
        )

        generate_reports = Activity(
            name="Generate Payroll Reports",
            description=(
                "Prepare standardized payroll reports "
                "from processed payroll data."
            ),
            process_id=reporting_process.id,
        )

        db.add_all([
            validate_employee_data,
            generate_reports,
        ])

        db.flush()

        # -------------------------
        # Roles
        # -------------------------

        payroll_analyst = Role(
            name="Payroll Analyst",
            description=(
                "Analyzes payroll data, investigates discrepancies "
                "and prepares payroll reports."
            ),
        )

        payroll_specialist = Role(
            name="Payroll Specialist",
            description=(
                "Performs operational payroll processing "
                "and validation activities."
            ),
        )

        hr_operations = Role(
            name="HR Operations Specialist",
            description=(
                "Maintains employee information and supports "
                "HR operational processes."
            ),
        )

        db.add_all([
            payroll_analyst,
            payroll_specialist,
            hr_operations,
        ])

        db.flush()

        # -------------------------
        # Skills
        # -------------------------

        sql = Skill(
            name="SQL",
            category="Technical",
            description="Ability to query and analyze structured data.",
        )

        data_validation = Skill(
            name="Data Validation",
            category="Analytical",
            description="Ability to identify invalid or inconsistent data.",
        )

        payroll_rules = Skill(
            name="Payroll Rules",
            category="Domain",
            description="Knowledge of payroll processing rules.",
        )

        reporting = Skill(
            name="Reporting",
            category="Analytical",
            description="Ability to prepare operational and management reports.",
        )

        data_analysis = Skill(
            name="Data Analysis",
            category="Analytical",
            description="Ability to interpret structured business data.",
        )

        excel = Skill(
            name="Excel",
            category="Technical",
            description="Spreadsheet-based data analysis and reporting.",
        )

        db.add_all([
            sql,
            data_validation,
            payroll_rules,
            reporting,
            data_analysis,
            excel,
        ])

        db.flush()

        # -------------------------
        # Activity → Roles
        # -------------------------

        validate_employee_data.roles.extend([
            payroll_specialist,
            hr_operations,
            payroll_analyst,
        ])

        generate_reports.roles.extend([
            payroll_analyst,
            payroll_specialist,
        ])

        # -------------------------
        # Role → Skills
        # -------------------------

        payroll_analyst.skills.extend([
            sql,
            data_validation,
            reporting,
            data_analysis,
            excel,
        ])

        payroll_specialist.skills.extend([
            payroll_rules,
            data_validation,
            reporting,
            excel,
        ])

        hr_operations.skills.extend([
            data_validation,
            excel,
            payroll_rules,
        ])

        # -------------------------
        # AI Opportunity
        # -------------------------

        ai_reporting = AIOpportunity(
            name="Automated Payroll Reporting",
            description=(
                "Automatically generate standardized payroll "
                "reports from validated payroll data."
            ),
            automation_level="High",
            automation_score=88,
            rationale=(
                "The activity is repetitive, standardized and "
                "based on structured data."
            ),
            activity=generate_reports,
        )

        db.add(ai_reporting)

        # -------------------------
        # Future Change
        # -------------------------

        future_change = FutureChange(
            change_type="Role Transformation",
            description=(
                "Payroll analysts may shift from manual report "
                "preparation toward exception analysis and "
                "AI-assisted analytics."
            ),
            timeframe="12-24 months",
            activity=generate_reports,
        )

        db.add(future_change)

        db.commit()

        print("Database seeded successfully.")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_database()