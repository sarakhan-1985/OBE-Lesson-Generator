import streamlit as st

from database import (
    create_tables,
    add_course,
    get_courses,
    delete_course,
    add_plo,
    get_plos,
    delete_plo,
    add_clo,
    get_clos,
    delete_clo,
    add_lesson_plan,
    get_lesson_plans,
    delete_lesson_plan
)


# =========================================================
# STREAMLIT PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="OBE Lesson Planning Assistant",
    page_icon="🎓",
    layout="wide"
)


# =========================================================
# DATABASE
# =========================================================

create_tables()


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .main-title {
        font-size: 40px;
        font-weight: 800;
        margin-bottom: 5px;
    }

    .subtitle {
        font-size: 18px;
        color: #64748b;
        margin-bottom: 25px;
    }

    .dashboard-card {
        padding: 25px;
        border-radius: 18px;
        border: 1px solid #e2e8f0;
        background-color: white;
        margin-bottom: 20px;
    }

    .obe-box {
        padding: 18px;
        border-radius: 15px;
        background-color: #f0fdfa;
        border-left: 5px solid #14b8a6;
        margin-top: 12px;
        margin-bottom: 15px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# SESSION STATE
# =========================================================

if "page" not in st.session_state:
    st.session_state.page = "dashboard"


# =========================================================
# NAVIGATION
# =========================================================

def go_to(page_name):

    st.session_state.page = page_name
    st.rerun()


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.title("🎓 OBE Planner")

    st.caption(
        "Outcome-Based Education Lesson Planning Assistant"
    )

    st.divider()

    if st.button(
        "🏠 Dashboard",
        use_container_width=True
    ):
        go_to("dashboard")

    if st.button(
        "📚 Course Setup",
        use_container_width=True
    ):
        go_to("courses")

    if st.button(
        "🎯 PLOs & CLOs",
        use_container_width=True
    ):
        go_to("outcomes")

    if st.button(
        "📝 Lesson Planner",
        use_container_width=True
    ):
        go_to("lesson_planner")

    if st.button(
        "💾 Saved Plans",
        use_container_width=True
    ):
        go_to("saved_plans")


# =========================================================
# DASHBOARD
# =========================================================

def dashboard():

    st.markdown(
        """
        <div class="main-title">
            OBE Lesson Planning Assistant
        </div>

        <div class="subtitle">
            Design aligned, outcome-focused lessons using OBE principles.
        </div>
        """,
        unsafe_allow_html=True
    )

    courses = get_courses()
    plos = get_plos()
    clos = get_clos()
    plans = get_lesson_plans()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Courses",
            len(courses)
        )

    with col2:
        st.metric(
            "PLOs",
            len(plos)
        )

    with col3:
        st.metric(
            "CLOs",
            len(clos)
        )

    with col4:
        st.metric(
            "Lesson Plans",
            len(plans)
        )

    st.divider()

    st.subheader(
        "Build Your OBE-Aligned Lesson"
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        with st.container(border=True):

            st.subheader("1️⃣ Course Setup")

            st.write(
                "Add the programme, course code, "
                "course title and credit hours."
            )

            if st.button(
                "Open Course Setup",
                key="dashboard_course",
                use_container_width=True
            ):
                go_to("courses")

    with col2:

        with st.container(border=True):

            st.subheader("2️⃣ Define Outcomes")

            st.write(
                "Add PLOs and CLOs and map "
                "course outcomes to programme outcomes."
            )

            if st.button(
                "Open Outcomes",
                key="dashboard_outcomes",
                use_container_width=True
            ):
                go_to("outcomes")

    with col3:

        with st.container(border=True):

            st.subheader("3️⃣ Plan the Lesson")

            st.write(
                "Design lesson outcomes, activities "
                "and assessment aligned with the CLO."
            )

            if st.button(
                "Open Lesson Planner",
                key="dashboard_lesson",
                use_container_width=True
            ):
                go_to("lesson_planner")


# =========================================================
# COURSE SETUP
# =========================================================

def course_setup():

    st.title(
        "📚 Course Setup"
    )

    st.write(
        "Create and manage courses for your OBE lesson plans."
    )

    st.divider()

    with st.form(
        "course_form",
        clear_on_submit=True
    ):

        programme = st.text_input(
            "Programme",
            placeholder="e.g. BS Computer Science"
        )

        course_code = st.text_input(
            "Course Code",
            placeholder="e.g. SS1001"
        )

        course_title = st.text_input(
            "Course Title",
            placeholder="e.g. Functional English"
        )

        credit_hours = st.number_input(
            "Credit Hours",
            min_value=1,
            max_value=6,
            value=3
        )

        save_course = st.form_submit_button(
            "💾 Save Course",
            use_container_width=True
        )

    if save_course:

        if not programme.strip():

            st.error(
                "Please enter the programme."
            )

        elif not course_code.strip():

            st.error(
                "Please enter the course code."
            )

        elif not course_title.strip():

            st.error(
                "Please enter the course title."
            )

        else:

            add_course(
                programme.strip(),
                course_code.strip(),
                course_title.strip(),
                int(credit_hours)
            )

            st.success(
                "Course saved successfully!"
            )

            st.rerun()

    st.divider()

    st.subheader(
        "Existing Courses"
    )

    courses = get_courses()

    if not courses:

        st.info(
            "No courses have been added yet."
        )

    else:

        for course in courses:

            with st.container(border=True):

                col1, col2 = st.columns(
                    [5, 1]
                )

                with col1:

                    st.subheader(
                        f"{course['course_code']} - "
                        f"{course['course_title']}"
                    )

                    st.write(
                        f"**Programme:** "
                        f"{course['programme']}"
                    )

                    st.write(
                        f"**Credit Hours:** "
                        f"{course['credit_hours']}"
                    )

                with col2:

                    if st.button(
                        "🗑 Delete",
                        key=f"delete_course_{course['id']}",
                        use_container_width=True
                    ):

                        delete_course(
                            course["id"]
                        )

                        st.success(
                            "Course deleted."
                        )

                        st.rerun()


# =========================================================
# PLOs & CLOs
# =========================================================

def outcomes_page():

    st.title(
        "🎯 PLOs & CLOs"
    )

    st.write(
        "Define programme and course learning outcomes "
        "and establish OBE alignment."
    )

    st.divider()

    tab1, tab2 = st.tabs(
        [
            "Programme Learning Outcomes",
            "Course Learning Outcomes"
        ]
    )

    # =====================================================
    # PLO TAB
    # =====================================================

    with tab1:

        st.subheader(
            "Add Programme Learning Outcome"
        )

        with st.form(
            "plo_form",
            clear_on_submit=True
        ):

            programme = st.text_input(
                "Programme",
                key="plo_programme",
                placeholder="e.g. BS Computer Science"
            )

            plo_code = st.text_input(
                "PLO Code",
                placeholder="e.g. PLO-1"
            )

            plo_description = st.text_area(
                "PLO Description"
            )

            save_plo = st.form_submit_button(
                "💾 Add PLO",
                use_container_width=True
            )

        if save_plo:

            if not programme.strip():

                st.error(
                    "Please enter the programme."
                )

            elif not plo_code.strip():

                st.error(
                    "Please enter the PLO code."
                )

            elif not plo_description.strip():

                st.error(
                    "Please enter the PLO description."
                )

            else:

                add_plo(
                    programme.strip(),
                    plo_code.strip(),
                    plo_description.strip()
                )

                st.success(
                    "PLO saved successfully!"
                )

                st.rerun()

        st.divider()

        st.subheader(
            "Saved PLOs"
        )

        plos = get_plos()

        if not plos:

            st.info(
                "No PLOs have been added yet."
            )

        else:

            for plo in plos:

                with st.container(border=True):

                    col1, col2 = st.columns(
                        [5, 1]
                    )

                    with col1:

                        st.markdown(
                            f"### {plo['plo_code']}"
                        )

                        st.write(
                            f"**Programme:** "
                            f"{plo['programme']}"
                        )

                        st.write(
                            plo["description"]
                        )

                    with col2:

                        if st.button(
                            "🗑 Delete",
                            key=f"delete_plo_{plo['id']}",
                            use_container_width=True
                        ):

                            delete_plo(
                                plo["id"]
                            )

                            st.rerun()

    # =====================================================
    # CLO TAB
    # =====================================================

    with tab2:

        courses = get_courses()

        if not courses:

            st.warning(
                "Please add a course before creating CLOs."
            )

        else:

            st.subheader(
                "Add Course Learning Outcome"
            )

            course_options = {
                f"{course['course_code']} - "
                f"{course['course_title']}":
                course["id"]
                for course in courses
            }

            course_label = st.selectbox(
                "Select Course",
                list(course_options.keys()),
                key="clo_course_select"
            )

            course_id = course_options[
                course_label
            ]

            selected_course = next(
                course
                for course in courses
                if course["id"] == course_id
            )

            matching_plos = get_plos(
                selected_course["programme"]
            )

            plo_options = {
                "No PLO Mapping": None
            }

            for plo in matching_plos:

                plo_options[
                    f"{plo['plo_code']} - "
                    f"{plo['description']}"
                ] = plo["id"]

            with st.form(
                "clo_form",
                clear_on_submit=True
            ):

                clo_code = st.text_input(
                    "CLO Code",
                    placeholder="e.g. CLO-1"
                )

                clo_description = st.text_area(
                    "CLO Description"
                )

                bloom_level = st.selectbox(
                    "Bloom's Taxonomy Level",
                    [
                        "Remember",
                        "Understand",
                        "Apply",
                        "Analyze",
                        "Evaluate",
                        "Create"
                    ]
                )

                plo_label = st.selectbox(
                    "Map to PLO",
                    list(plo_options.keys())
                )

                save_clo = st.form_submit_button(
                    "💾 Add CLO",
                    use_container_width=True
                )

            if save_clo:

                if not clo_code.strip():

                    st.error(
                        "Please enter the CLO code."
                    )

                elif not clo_description.strip():

                    st.error(
                        "Please enter the CLO description."
                    )

                else:

                    add_clo(
                        course_id,
                        clo_code.strip(),
                        clo_description.strip(),
                        bloom_level,
                        plo_options[plo_label]
                    )

                    st.success(
                        "CLO saved successfully!"
                    )

                    st.rerun()

        st.divider()

        st.subheader(
            "Saved CLOs"
        )

        clos = get_clos()

        if not clos:

            st.info(
                "No CLOs have been added yet."
            )

        else:

            for clo in clos:

                with st.container(border=True):

                    col1, col2 = st.columns(
                        [5, 1]
                    )

                    with col1:

                        st.markdown(
                            f"### {clo['clo_code']} "
                            f"— {clo['course_code']}"
                        )

                        st.write(
                            clo["description"]
                        )

                        st.write(
                            f"**Bloom Level:** "
                            f"{clo['bloom_level'] or '-'}"
                        )

                        st.write(
                            f"**Mapped PLO:** "
                            f"{clo['plo_code'] or '-'}"
                        )

                    with col2:

                        if st.button(
                            "🗑 Delete",
                            key=f"delete_clo_{clo['id']}",
                            use_container_width=True
                        ):

                            delete_clo(
                                clo["id"]
                            )

                            st.rerun()


# =========================================================
# OBE ALIGNMENT CHECK
# =========================================================

def check_alignment(
    clo,
    lesson_outcome,
    activity,
    assessment_task
):

    issues = []

    if not lesson_outcome.strip():

        issues.append(
            "Lesson Learning Outcome is missing."
        )

    if not activity.strip():

        issues.append(
            "Teaching / Learning Activity is missing."
        )

    if not assessment_task.strip():

        issues.append(
            "Assessment Task is missing."
        )

    if issues:

        st.error(
            "OBE alignment is incomplete."
        )

        for issue in issues:

            st.write(
                f"• {issue}"
            )

        return

    bloom_level = clo["bloom_level"]

    st.success(
        "Core OBE alignment elements are present."
    )

    st.markdown(
        f"""
        <div class="obe-box">

        <b>Selected CLO:</b>
        {clo['clo_code']}<br><br>

        <b>CLO Bloom Level:</b>
        {bloom_level or '-'}<br><br>

        <b>Alignment Chain:</b><br>
        CLO → Lesson Outcome → Activity → Assessment

        </div>
        """,
        unsafe_allow_html=True
    )

    st.info(
        "Review whether the lesson outcome, "
        "activity and assessment require learners "
        "to demonstrate the same level of learning "
        "as the selected CLO."
    )


# =========================================================
# LESSON PLANNER
# =========================================================

def lesson_planner():

    st.title(
        "📝 OBE Lesson Planner"
    )

    st.write(
        "Build a lesson by aligning the selected CLO, "
        "lesson outcome, teaching activity and assessment."
    )

    st.divider()

    courses = get_courses()

    if not courses:

        st.warning(
            "Please add a course first."
        )

        if st.button(
            "Go to Course Setup"
        ):
            go_to("courses")

        return

    course_options = {
        f"{course['course_code']} - "
        f"{course['course_title']}":
        course["id"]
        for course in courses
    }

    selected_course_label = st.selectbox(
        "Select Course",
        list(course_options.keys())
    )

    selected_course = course_options[
        selected_course_label
    ]

    clos = get_clos(
        selected_course
    )

    if not clos:

        st.warning(
            "No CLOs are available for this course. "
            "Please add a CLO first."
        )

        return

    clo_options = {
        f"{clo['clo_code']} - "
        f"{clo['description']} "
        f"[{clo['bloom_level']}]":
        clo["id"]
        for clo in clos
    }

    selected_clo_label = st.selectbox(
        "Select CLO",
        list(clo_options.keys())
    )

    selected_clo = clo_options[
        selected_clo_label
    ]

    selected_clo_record = next(
        clo
        for clo in clos
        if clo["id"] == selected_clo
    )

    st.info(
        f"Selected CLO: "
        f"{selected_clo_record['description']}"
    )

    st.caption(
        f"Bloom Level: "
        f"{selected_clo_record['bloom_level']}"
    )

    st.divider()

    topic = st.text_input(
        "Lesson Topic",
        placeholder="Enter the topic of the lesson"
    )

    duration = st.number_input(
        "Lesson Duration (minutes)",
        min_value=1,
        max_value=300,
        value=60
    )

    lesson_outcome = st.text_area(
        "Lesson Learning Outcome",
        placeholder=(
            "By the end of the lesson, "
            "students will be able to..."
        )
    )

    teaching_method = st.selectbox(
        "Teaching Method",
        [
            "",
            "Interactive Lecture",
            "Discussion",
            "Collaborative Learning",
            "Problem-Based Learning",
            "Project-Based Learning",
            "Flipped Classroom",
            "Demonstration",
            "Case-Based Learning",
            "Inquiry-Based Learning"
        ]
    )

    activity = st.text_area(
        "Teaching / Learning Activity",
        placeholder=(
            "Describe what students will do "
            "during the lesson."
        )
    )

    assessment_method = st.selectbox(
        "Assessment Method",
        [
            "",
            "Quiz",
            "Observation",
            "Presentation",
            "Written Task",
            "Peer Assessment",
            "Self-Assessment",
            "Exit Ticket",
            "Practical Task",
            "Discussion",
            "Project"
        ]
    )

    assessment_task = st.text_area(
        "Assessment Task",
        placeholder=(
            "Describe how students will "
            "demonstrate achievement of the outcome."
        )
    )

    success_criterion = st.text_area(
        "Success Criterion",
        placeholder=(
            "What evidence will show that "
            "the lesson outcome has been achieved?"
        )
    )

    evaluation = st.text_area(
        "Evaluation / Improvement Plan",
        placeholder=(
            "How will the teacher evaluate "
            "the lesson and improve it next time?"
        )
    )

    st.divider()

    # =====================================================
    # BUTTONS
    # =====================================================

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "✅ Check OBE Alignment",
            use_container_width=True
        ):

            check_alignment(
                selected_clo_record,
                lesson_outcome,
                activity,
                assessment_task
            )

    with col2:

        if st.button(
            "💾 Save Lesson Plan",
            use_container_width=True,
            type="primary"
        ):

            if not selected_course:

                st.error(
                    "Please select a course first."
                )

            elif not selected_clo:

                st.error(
                    "Please select a CLO first."
                )

            elif not topic.strip():

                st.error(
                    "Please enter the lesson topic."
                )

            elif not lesson_outcome.strip():

                st.error(
                    "Please enter the lesson learning outcome."
                )

            else:

                add_lesson_plan(
                    selected_course,
                    selected_clo,
                    topic.strip(),
                    int(duration),
                    lesson_outcome.strip(),
                    teaching_method,
                    activity.strip(),
                    assessment_method,
                    assessment_task.strip(),
                    success_criterion.strip(),
                    evaluation.strip()
                )

                st.success(
                    "Lesson plan saved successfully!"
                )


# =========================================================
# SAVED LESSON PLANS
# =========================================================

def saved_plans_page():

    st.title(
        "💾 Saved Lesson Plans"
    )

    st.write(
        "View and manage previously saved OBE lesson plans."
    )

    st.divider()

    plans = get_lesson_plans()

    if not plans:

        st.info(
            "No lesson plans have been saved yet."
        )

        return

    for plan in plans:

        with st.container(border=True):

            # -------------------------------------------------
            # HEADER
            # -------------------------------------------------

            header_col, delete_col = st.columns(
                [5, 1]
            )

            with header_col:

                st.subheader(
                    plan["topic"]
                )

                st.markdown(
                    f"""
                    **{plan['course_code']} - {plan['course_title']}**

                    **CLO:** {plan['clo_code']}  
                    **Bloom Level:** {plan['bloom_level'] or '-'}
                    """
                )

            with delete_col:

                if st.button(
                    "🗑 Delete",
                    key=f"delete_plan_{plan['id']}",
                    use_container_width=True
                ):

                    delete_lesson_plan(
                        plan["id"]
                    )

                    st.success(
                        "Lesson plan deleted."
                    )

                    st.rerun()

            st.divider()

            # -------------------------------------------------
            # QUICK INFORMATION
            # -------------------------------------------------

            col1, col2, col3 = st.columns(3)

            with col1:

                st.markdown(
                    "**Duration**"
                )

                st.write(
                    f"{plan['duration'] or '-'} minutes"
                )

            with col2:

                st.markdown(
                    "**Teaching Method**"
                )

                st.write(
                    plan["teaching_method"] or "-"
                )

            with col3:

                st.markdown(
                    "**Assessment Method**"
                )

                st.write(
                    plan["assessment_method"] or "-"
                )

            st.divider()

            # -------------------------------------------------
            # LESSON OUTCOME
            # -------------------------------------------------

            st.markdown(
                "### 🎯 Lesson Learning Outcome"
            )

            st.write(
                plan["lesson_outcome"] or "-"
            )

            # -------------------------------------------------
            # ACTIVITY
            # -------------------------------------------------

            st.markdown(
                "### 👥 Teaching / Learning Activity"
            )

            st.write(
                plan["activity"] or "-"
            )

            # -------------------------------------------------
            # ASSESSMENT
            # -------------------------------------------------

            st.markdown(
                "### 📝 Assessment Task"
            )

            st.write(
                plan["assessment_task"] or "-"
            )

            # -------------------------------------------------
            # SUCCESS CRITERION
            # -------------------------------------------------

            st.markdown(
                "### ✅ Success Criterion"
            )

            st.write(
                plan["success_criterion"] or "-"
            )

            # -------------------------------------------------
            # EVALUATION
            # -------------------------------------------------

            st.markdown(
                "### 🔄 Evaluation / Improvement Plan"
            )

            st.write(
                plan["evaluation"] or "-"
            )


# =========================================================
# PAGE ROUTER
# =========================================================

if st.session_state.page == "dashboard":

    dashboard()

elif st.session_state.page == "courses":

    course_setup()

elif st.session_state.page == "outcomes":

    outcomes_page()

elif st.session_state.page == "lesson_planner":

    lesson_planner()

elif st.session_state.page == "saved_plans":

    saved_plans_page()

else:

    dashboard()
