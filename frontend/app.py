import requests
import streamlit as st


API_URL = "http://127.0.0.1:8000"


# ============================================================
# Page configuration
# ============================================================

st.set_page_config(
    page_title="Workforce Intelligence",
    page_icon="🧠",
    layout="wide",
)


# ============================================================
# Session state
# ============================================================

if "impact_data" not in st.session_state:
    st.session_state.impact_data = None

if "ai_explanation" not in st.session_state:
    st.session_state.ai_explanation = None

if "selected_activity_id" not in st.session_state:
    st.session_state.selected_activity_id = None


# ============================================================
# Header
# ============================================================

st.title("Workforce Intelligence Graph")

st.markdown(
    """
    **Process × Role × Skill × AI Impact**

    Explore how AI automation of an activity can affect
    roles, skills and future workforce requirements.
    """
)


# ============================================================
# Backend connection
# ============================================================

try:

    response = requests.get(
        f"{API_URL}/activities/",
        timeout=5,
    )

    response.raise_for_status()

    activities = response.json()

except Exception as e:

    st.error(
        "Could not connect to the FastAPI backend."
    )

    st.code(
        "uvicorn backend.main:app --reload"
    )

    st.caption(
        f"Backend error: {e}"
    )

    st.stop()


if not activities:

    st.warning(
        "No activities found in the database."
    )

    st.stop()


# ============================================================
# Activity selection
# ============================================================

st.divider()

st.subheader("1. Select an Activity")


activity_options = {
    activity["name"]: activity
    for activity in activities
}


selected_name = st.selectbox(
    "Activity",
    activity_options.keys(),
)


selected_activity = activity_options[
    selected_name
]


st.write(
    f"**Process:** {selected_activity['process']}"
)


if selected_activity.get("description"):

    st.caption(
        selected_activity["description"]
    )


# ============================================================
# Detect activity change
# ============================================================

current_activity_id = selected_activity["id"]


if (
    st.session_state.selected_activity_id
    != current_activity_id
):

    st.session_state.impact_data = None
    st.session_state.ai_explanation = None

    st.session_state.selected_activity_id = (
        current_activity_id
    )


# ============================================================
# Analyze button
# ============================================================

if st.button(
    "Analyze Cascading Impact",
    type="primary",
):

    try:

        response = requests.get(
            f"{API_URL}/activities/"
            f"{selected_activity['id']}/cascade",
            timeout=10,
        )

        response.raise_for_status()

        # Save analysis so it survives Streamlit reruns
        st.session_state.impact_data = (
            response.json()
        )

        # New analysis = new explanation
        st.session_state.ai_explanation = None

    except Exception as e:

        st.error(
            f"Impact analysis failed: {e}"
        )

        st.stop()


# ============================================================
# Get stored impact data
# ============================================================

data = st.session_state.impact_data


# ============================================================
# Only show results after analysis exists
# ============================================================

if data:

    # ========================================================
    # AI Opportunity
    # ========================================================

    st.divider()

    st.subheader("2. AI Opportunity")

    opportunity = data.get(
        "ai_opportunity"
    )


    if opportunity:

        col1, col2, col3 = st.columns(3)


        with col1:

            st.metric(
                "Opportunity",
                opportunity.get(
                    "name",
                    "N/A"
                ),
            )


        with col2:

            st.metric(
                "Automation",
                opportunity.get(
                    "automation_level",
                    "N/A"
                ),
            )


        with col3:

            score = opportunity.get(
                "automation_score",
                0
            )

            st.metric(
                "Automation Score",
                f"{score:.0%}",
            )


        if opportunity.get("rationale"):

            st.info(
                opportunity["rationale"]
            )


    else:

        st.warning(
            "No AI opportunity defined "
            "for this activity."
        )


    # ========================================================
    # Overall impact
    # ========================================================

    st.divider()

    st.subheader("3. Overall Impact")


    overall = data.get(
        "overall_impact",
        {}
    )


    col1, col2 = st.columns(2)


    with col1:

        st.metric(
            "Impact Level",
            overall.get(
                "level",
                "N/A"
            ),
        )


    with col2:

        st.metric(
            "Impact Score",
            f"{overall.get('score', 0):.0%}",
        )


    # ========================================================
    # Affected roles
    # ========================================================

    st.divider()

    st.subheader("4. Affected Roles")


    roles = data.get(
        "affected_roles",
        []
    )


    if roles:

        for role in roles:

            role_name = role.get(
                "name",
                "Unknown Role"
            )

            impact_level = role.get(
                "impact_level",
                "N/A"
            )

            impact_score = role.get(
                "impact_score",
                0
            )


            with st.expander(
                f"{role_name} — "
                f"{impact_level}"
            ):

                st.write(
                    f"Impact score: "
                    f"**{impact_score:.0%}**"
                )


                skills = role.get(
                    "skills",
                    []
                )


                if skills:

                    st.write(
                        "**Associated Skills**"
                    )

                    for skill in skills:

                        if isinstance(
                            skill,
                            dict
                        ):

                            st.write(
                                f"- "
                                f"{skill.get('name', 'Unknown')}"
                            )

                        else:

                            st.write(
                                f"- {skill}"
                            )

                else:

                    st.write(
                        "No skills listed."
                    )


    else:

        st.info(
            "No affected roles found."
        )


    # ========================================================
    # Skill impact
    # ========================================================

    st.divider()

    st.subheader("5. Skill Impact")


    changes = data.get(
        "skill_changes",
        {}
    )


    col1, col2, col3 = st.columns(3)


    # --------------------------------------------------------
    # Declining
    # --------------------------------------------------------

    with col1:

        st.markdown(
            "### ↓ Declining"
        )


        declining = changes.get(
            "declining",
            []
        )


        if declining:

            for skill in declining:

                if isinstance(
                    skill,
                    dict
                ):

                    st.write(
                        f"**{skill.get('name', 'Unknown')}**"
                    )

                    if skill.get("reason"):

                        st.caption(
                            skill["reason"]
                        )

                else:

                    st.write(
                        f"**{skill}**"
                    )

        else:

            st.write(
                "None identified."
            )


    # --------------------------------------------------------
    # Stable
    # --------------------------------------------------------

    with col2:

        st.markdown(
            "### → Stable"
        )


        stable = changes.get(
            "stable",
            []
        )


        if stable:

            for skill in stable:

                if isinstance(
                    skill,
                    dict
                ):

                    st.write(
                        f"**{skill.get('name', 'Unknown')}**"
                    )

                else:

                    st.write(
                        f"**{skill}**"
                    )

        else:

            st.write(
                "None identified."
            )


    # --------------------------------------------------------
    # Emerging
    # --------------------------------------------------------

    with col3:

        st.markdown(
            "### ↑ Emerging"
        )


        emerging = changes.get(
            "emerging",
            []
        )


        if emerging:

            for skill in emerging:

                if isinstance(
                    skill,
                    dict
                ):

                    st.write(
                        f"**{skill.get('name', 'Unknown')}**"
                    )

                    if skill.get("reason"):

                        st.caption(
                            skill["reason"]
                        )

                else:

                    st.write(
                        f"**{skill}**"
                    )

        else:

            st.write(
                "None identified."
            )


    # ========================================================
    # Future change
    # ========================================================

    st.divider()

    st.subheader("6. Future Change")


    future_changes = data.get(
        "future_changes",
        []
    )


    if future_changes:

        for change in future_changes:

            change_type = change.get(
                "change_type",
                "Future Change"
            )

            timeframe = change.get(
                "timeframe",
                ""
            )

            description = change.get(
                "description",
                ""
            )


            st.markdown(
                f"**{change_type}** "
                f"— {timeframe}"
            )


            if description:

                st.write(
                    description
                )

    else:

        st.info(
            "No future change analysis available."
        )


    # ========================================================
    # AI Workforce Explanation
    # ========================================================

    st.divider()

    st.subheader(
        "7. AI Workforce Explanation"
    )


    st.caption(
        "Generated from the structured impact "
        "analysis using the local Gemma 2B model."
    )


    # --------------------------------------------------------
    # Generate explanation
    # --------------------------------------------------------

    if st.button(
        "Generate AI Explanation"
    ):

        with st.spinner(
            "Gemma is analyzing the workforce impact..."
        ):

            try:

                llm_response = requests.post(
                    f"{API_URL}/ai/explain",
                    json=data,
                    timeout=120,
                )


                llm_response.raise_for_status()


                st.session_state.ai_explanation = (
                    llm_response.json().get(
                        "explanation",
                        ""
                    )
                )


            except Exception as e:

                st.error(
                    f"AI explanation failed: {e}"
                )


    # --------------------------------------------------------
    # Display explanation
    # --------------------------------------------------------

    if st.session_state.ai_explanation:

        st.markdown(
            st.session_state.ai_explanation
        )
