from backend.database import SessionLocal
from backend.models.entities import (
    Industry,
    ValueChain,
    Process,
    Activity,
    Role,
    Skill,
)


def get_or_create(db, model, defaults=None, **kwargs):
    """
    Find an existing record or create a new one.
    """
    instance = db.query(model).filter_by(**kwargs).first()

    if instance:
        return instance

    params = dict(kwargs)

    if defaults:
        params.update(defaults)

    instance = model(**params)
    db.add(instance)
    db.flush()

    return instance


def add_relationship(parent_list, child):
    """
    Add a relationship only if it does not already exist.
    """
    if child not in parent_list:
        parent_list.append(child)


def expand_database():

    db = SessionLocal()

    try:

        # =====================================================
        # INDUSTRY
        # =====================================================

        industry = (
            db.query(Industry)
            .filter(
                Industry.name
                == "Human Resources & Payroll Operations"
            )
            .first()
        )

        if not industry:
            raise Exception(
                "Base industry not found. "
                "Run seed_data.py first."
            )

        # =====================================================
        # VALUE CHAINS
        # =====================================================

        employee_data = get_or_create(
            db,
            ValueChain,
            name="Employee Data Management",
            industry_id=industry.id,
            defaults={
                "description": (
                    "Management, validation and maintenance "
                    "of employee information."
                )
            },
        )

        payroll_processing = get_or_create(
            db,
            ValueChain,
            name="Payroll Processing",
            industry_id=industry.id,
        )

        payroll_compliance = get_or_create(
            db,
            ValueChain,
            name="Payroll Compliance",
            industry_id=industry.id,
            defaults={
                "description": (
                    "Activities required to ensure payroll "
                    "complies with tax and regulatory requirements."
                )
            },
        )

        payroll_reporting = get_or_create(
            db,
            ValueChain,
            name="Payroll Reporting",
            industry_id=industry.id,
            defaults={
                "description": (
                    "Generation, analysis and distribution "
                    "of payroll information."
                )
            },
        )

        # =====================================================
        # PROCESSES
        # =====================================================

        employee_validation = get_or_create(
            db,
            Process,
            name="Employee Data Validation",
            value_chain_id=employee_data.id,
            defaults={
                "description": (
                    "Validate employee records for "
                    "completeness and consistency."
                )
            },
        )

        employee_changes = get_or_create(
            db,
            Process,
            name="Employee Change Management",
            value_chain_id=employee_data.id,
            defaults={
                "description": (
                    "Process changes to employee information "
                    "that affect HR and payroll."
                )
            },
        )

        payroll_input = get_or_create(
            db,
            Process,
            name="Payroll Input Validation",
            value_chain_id=payroll_processing.id,
        )

        payroll_calculation = get_or_create(
            db,
            Process,
            name="Payroll Calculation",
            value_chain_id=payroll_processing.id,
            defaults={
                "description": (
                    "Calculate employee payroll based on "
                    "validated inputs and payroll rules."
                )
            },
        )

        payroll_reconciliation = get_or_create(
            db,
            Process,
            name="Payroll Reconciliation",
            value_chain_id=payroll_processing.id,
            defaults={
                "description": (
                    "Compare payroll outputs against expected "
                    "results and identify discrepancies."
                )
            },
        )

        tax_validation = get_or_create(
            db,
            Process,
            name="Tax Compliance Validation",
            value_chain_id=payroll_compliance.id,
            defaults={
                "description": (
                    "Validate payroll calculations against "
                    "applicable tax requirements."
                )
            },
        )

        regulatory_reporting = get_or_create(
            db,
            Process,
            name="Regulatory Reporting",
            value_chain_id=payroll_compliance.id,
            defaults={
                "description": (
                    "Prepare payroll information required "
                    "for regulatory reporting."
                )
            },
        )

        payroll_reporting_process = get_or_create(
            db,
            Process,
            name="Payroll Reporting",
            value_chain_id=payroll_reporting.id,
        )

        payroll_analytics = get_or_create(
            db,
            Process,
            name="Payroll Analytics",
            value_chain_id=payroll_reporting.id,
            defaults={
                "description": (
                    "Analyze payroll data to identify trends, "
                    "exceptions and workforce insights."
                )
            },
        )

        # =====================================================
        # ACTIVITIES
        # =====================================================

        # Employee Data Validation

        check_completeness = get_or_create(
            db,
            Activity,
            name="Check Employee Data Completeness",
            process_id=employee_validation.id,
            defaults={
                "description": (
                    "Identify missing employee information "
                    "required for payroll and HR processes."
                )
            },
        )

        detect_data_errors = get_or_create(
            db,
            Activity,
            name="Detect Employee Data Errors",
            process_id=employee_validation.id,
            defaults={
                "description": (
                    "Identify inconsistent or invalid "
                    "employee records."
                )
            },
        )

        # Employee Change Management

        process_salary_changes = get_or_create(
            db,
            Activity,
            name="Process Salary Changes",
            process_id=employee_changes.id,
            defaults={
                "description": (
                    "Validate and process employee salary "
                    "changes before payroll."
                )
            },
        )

        process_employee_changes = get_or_create(
            db,
            Activity,
            name="Process Employee Changes",
            process_id=employee_changes.id,
            defaults={
                "description": (
                    "Process changes such as department, "
                    "location and employment status."
                )
            },
        )

        # Payroll Input Validation

        validate_employee_data = get_or_create(
            db,
            Activity,
            name="Validate Employee Data",
            process_id=payroll_input.id,
        )

        validate_payroll_inputs = get_or_create(
            db,
            Activity,
            name="Validate Payroll Inputs",
            process_id=payroll_input.id,
            defaults={
                "description": (
                    "Validate hours, earnings, deductions "
                    "and other payroll inputs."
                )
            },
        )

        # Payroll Calculation

        calculate_payroll = get_or_create(
            db,
            Activity,
            name="Calculate Payroll",
            process_id=payroll_calculation.id,
            defaults={
                "description": (
                    "Calculate gross pay, deductions, taxes "
                    "and net pay."
                )
            },
        )

        apply_payroll_rules = get_or_create(
            db,
            Activity,
            name="Apply Payroll Rules",
            process_id=payroll_calculation.id,
            defaults={
                "description": (
                    "Apply configured payroll policies "
                    "and calculation rules."
                )
            },
        )

        # Reconciliation

        compare_payroll_results = get_or_create(
            db,
            Activity,
            name="Compare Payroll Results",
            process_id=payroll_reconciliation.id,
            defaults={
                "description": (
                    "Compare payroll results with expected "
                    "values and historical results."
                )
            },
        )

        investigate_discrepancies = get_or_create(
            db,
            Activity,
            name="Investigate Payroll Discrepancies",
            process_id=payroll_reconciliation.id,
            defaults={
                "description": (
                    "Investigate differences identified "
                    "during payroll reconciliation."
                )
            },
        )

        # Compliance

        validate_tax_calculation = get_or_create(
            db,
            Activity,
            name="Validate Tax Calculations",
            process_id=tax_validation.id,
            defaults={
                "description": (
                    "Check payroll tax calculations against "
                    "applicable requirements."
                )
            },
        )

        check_regulatory_rules = get_or_create(
            db,
            Activity,
            name="Check Regulatory Rules",
            process_id=tax_validation.id,
            defaults={
                "description": (
                    "Validate payroll processing against "
                    "regulatory requirements."
                )
            },
        )

        prepare_regulatory_report = get_or_create(
            db,
            Activity,
            name="Prepare Regulatory Report",
            process_id=regulatory_reporting.id,
            defaults={
                "description": (
                    "Prepare standardized regulatory payroll reports."
                )
            },
        )

        # Reporting

        generate_reports = get_or_create(
            db,
            Activity,
            name="Generate Payroll Reports",
            process_id=payroll_reporting_process.id,
        )

        distribute_reports = get_or_create(
            db,
            Activity,
            name="Distribute Payroll Reports",
            process_id=payroll_reporting_process.id,
            defaults={
                "description": (
                    "Distribute payroll reports to authorized "
                    "stakeholders."
                )
            },
        )

        analyze_payroll_trends = get_or_create(
            db,
            Activity,
            name="Analyze Payroll Trends",
            process_id=payroll_analytics.id,
            defaults={
                "description": (
                    "Analyze payroll data for trends, anomalies "
                    "and workforce insights."
                )
            },
        )

        identify_payroll_anomalies = get_or_create(
            db,
            Activity,
            name="Identify Payroll Anomalies",
            process_id=payroll_analytics.id,
            defaults={
                "description": (
                    "Identify unusual payroll patterns and "
                    "potential anomalies."
                )
            },
        )

        # =====================================================
        # ROLES
        # =====================================================

        payroll_analyst = get_or_create(
            db,
            Role,
            name="Payroll Analyst",
            defaults={
                "description": (
                    "Analyzes payroll data, investigates "
                    "discrepancies and prepares payroll reports."
                )
            },
        )

        payroll_specialist = get_or_create(
            db,
            Role,
            name="Payroll Specialist",
            defaults={
                "description": (
                    "Performs operational payroll processing "
                    "and validation activities."
                )
            },
        )

        payroll_manager = get_or_create(
            db,
            Role,
            name="Payroll Manager",
            defaults={
                "description": (
                    "Oversees payroll operations, exceptions, "
                    "compliance and process performance."
                )
            },
        )

        hr_operations = get_or_create(
            db,
            Role,
            name="HR Operations Specialist",
            defaults={
                "description": (
                    "Maintains employee information and "
                    "supports HR operational processes."
                )
            },
        )

        hr_data_analyst = get_or_create(
            db,
            Role,
            name="HR Data Analyst",
            defaults={
                "description": (
                    "Analyzes HR and workforce data to "
                    "produce business insights."
                )
            },
        )

        compliance_specialist = get_or_create(
            db,
            Role,
            name="Payroll Compliance Specialist",
            defaults={
                "description": (
                    "Ensures payroll processes comply with "
                    "tax and regulatory requirements."
                )
            },
        )

        # =====================================================
        # SKILLS
        # =====================================================

        sql = get_or_create(
            db,
            Skill,
            name="SQL",
            defaults={
                "category": "Technical",
                "description": (
                    "Ability to query and analyze structured data."
                ),
            },
        )

        data_validation = get_or_create(
            db,
            Skill,
            name="Data Validation",
            defaults={
                "category": "Analytical",
                "description": (
                    "Ability to identify invalid or inconsistent data."
                ),
            },
        )

        payroll_rules = get_or_create(
            db,
            Skill,
            name="Payroll Rules",
            defaults={
                "category": "Domain",
                "description": (
                    "Knowledge of payroll processing rules."
                ),
            },
        )

        reporting = get_or_create(
            db,
            Skill,
            name="Reporting",
            defaults={
                "category": "Analytical",
                "description": (
                    "Ability to prepare operational and "
                    "management reports."
                ),
            },
        )

        data_analysis = get_or_create(
            db,
            Skill,
            name="Data Analysis",
            defaults={
                "category": "Analytical",
                "description": (
                    "Ability to interpret structured business data."
                ),
            },
        )

        excel = get_or_create(
            db,
            Skill,
            name="Excel",
            defaults={
                "category": "Technical",
                "description": (
                    "Spreadsheet-based data analysis and reporting."
                ),
            },
        )

        tax_compliance = get_or_create(
            db,
            Skill,
            name="Tax Compliance",
            defaults={
                "category": "Domain",
                "description": (
                    "Knowledge of payroll tax compliance requirements."
                ),
            },
        )

        regulatory_knowledge = get_or_create(
            db,
            Skill,
            name="Regulatory Knowledge",
            defaults={
                "category": "Domain",
                "description": (
                    "Knowledge of applicable payroll regulations."
                ),
            },
        )

        exception_management = get_or_create(
            db,
            Skill,
            name="Exception Management",
            defaults={
                "category": "Analytical",
                "description": (
                    "Ability to investigate and resolve "
                    "process exceptions."
                ),
            },
        )

        process_optimization = get_or_create(
            db,
            Skill,
            name="Process Optimization",
            defaults={
                "category": "Business",
                "description": (
                    "Ability to identify and improve inefficient "
                    "business processes."
                ),
            },
        )

        data_quality = get_or_create(
            db,
            Skill,
            name="Data Quality",
            defaults={
                "category": "Analytical",
                "description": (
                    "Ability to assess and improve the quality "
                    "of enterprise data."
                ),
            },
        )

        ai_analytics = get_or_create(
            db,
            Skill,
            name="AI-assisted Analytics",
            defaults={
                "category": "Emerging",
                "description": (
                    "Ability to use AI systems to support "
                    "business data analysis."
                ),
            },
        )

        ai_monitoring = get_or_create(
            db,
            Skill,
            name="AI Monitoring",
            defaults={
                "category": "Emerging",
                "description": (
                    "Ability to monitor AI-driven processes "
                    "and outputs."
                ),
            },
        )

        ai_governance = get_or_create(
            db,
            Skill,
            name="AI Governance",
            defaults={
                "category": "Emerging",
                "description": (
                    "Ability to manage risks, controls and "
                    "oversight for AI systems."
                ),
            },
        )

        # =====================================================
        # ACTIVITY → ROLE RELATIONSHIPS
        # =====================================================

        # Employee data

        for role in [
            payroll_analyst,
            payroll_specialist,
            hr_operations,
        ]:
            add_relationship(
                check_completeness.roles,
                role,
            )

        for role in [
            payroll_analyst,
            hr_operations,
            hr_data_analyst,
        ]:
            add_relationship(
                detect_data_errors.roles,
                role,
            )

        for role in [
            payroll_specialist,
            payroll_analyst,
            hr_operations,
        ]:
            add_relationship(
                process_salary_changes.roles,
                role,
            )

        for role in [
            hr_operations,
            payroll_specialist,
            payroll_analyst,
        ]:
            add_relationship(
                process_employee_changes.roles,
                role,
            )

        # Payroll input

        for role in [
            payroll_analyst,
            payroll_specialist,
            hr_operations,
        ]:
            add_relationship(
                validate_employee_data.roles,
                role,
            )

        for role in [
            payroll_specialist,
            payroll_analyst,
        ]:
            add_relationship(
                validate_payroll_inputs.roles,
                role,
            )

        # Calculation

        for role in [
            payroll_specialist,
            payroll_analyst,
            payroll_manager,
        ]:
            add_relationship(
                calculate_payroll.roles,
                role,
            )

        for role in [
            payroll_specialist,
            payroll_manager,
            compliance_specialist,
        ]:
            add_relationship(
                apply_payroll_rules.roles,
                role,
            )

        # Reconciliation

        for role in [
            payroll_analyst,
            payroll_specialist,
            payroll_manager,
        ]:
            add_relationship(
                compare_payroll_results.roles,
                role,
            )

        for role in [
            payroll_analyst,
            payroll_specialist,
            payroll_manager,
        ]:
            add_relationship(
                investigate_discrepancies.roles,
                role,
            )

        # Compliance

        for role in [
            compliance_specialist,
            payroll_analyst,
            payroll_manager,
        ]:
            add_relationship(
                validate_tax_calculation.roles,
                role,
            )

        for role in [
            compliance_specialist,
            payroll_manager,
        ]:
            add_relationship(
                check_regulatory_rules.roles,
                role,
            )

        for role in [
            compliance_specialist,
            payroll_manager,
            payroll_analyst,
        ]:
            add_relationship(
                prepare_regulatory_report.roles,
                role,
            )

        # Reporting

        for role in [
            payroll_analyst,
            payroll_specialist,
            payroll_manager,
        ]:
            add_relationship(
                generate_reports.roles,
                role,
            )

        for role in [
            payroll_analyst,
            payroll_specialist,
        ]:
            add_relationship(
                distribute_reports.roles,
                role,
            )

        for role in [
            payroll_analyst,
            hr_data_analyst,
            payroll_manager,
        ]:
            add_relationship(
                analyze_payroll_trends.roles,
                role,
            )

        for role in [
            payroll_analyst,
            hr_data_analyst,
            payroll_manager,
            payroll_specialist,
        ]:
            add_relationship(
                identify_payroll_anomalies.roles,
                role,
            )

        # =====================================================
        # ROLE → SKILL RELATIONSHIPS
        # =====================================================

        # Payroll Analyst

        for skill in [
            sql,
            data_validation,
            reporting,
            data_analysis,
            excel,
            exception_management,
            process_optimization,
            ai_analytics,
        ]:
            add_relationship(
                payroll_analyst.skills,
                skill,
            )

        # Payroll Specialist

        for skill in [
            payroll_rules,
            data_validation,
            reporting,
            excel,
            exception_management,
        ]:
            add_relationship(
                payroll_specialist.skills,
                skill,
            )

        # Payroll Manager

        for skill in [
            payroll_rules,
            reporting,
            data_analysis,
            exception_management,
            process_optimization,
            ai_monitoring,
            ai_governance,
        ]:
            add_relationship(
                payroll_manager.skills,
                skill,
            )

        # HR Operations

        for skill in [
            data_validation,
            excel,
            payroll_rules,
            data_quality,
        ]:
            add_relationship(
                hr_operations.skills,
                skill,
            )

        # HR Data Analyst

        for skill in [
            sql,
            data_analysis,
            reporting,
            data_quality,
            excel,
            ai_analytics,
        ]:
            add_relationship(
                hr_data_analyst.skills,
                skill,
            )

        # Compliance Specialist

        for skill in [
            tax_compliance,
            regulatory_knowledge,
            payroll_rules,
            data_validation,
            exception_management,
            ai_governance,
        ]:
            add_relationship(
                compliance_specialist.skills,
                skill,
            )

        db.commit()

        print("Database expanded successfully.")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    expand_database()