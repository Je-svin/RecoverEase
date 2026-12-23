
import streamlit as st
import pandas as pd
import hmac

from database.db import create_database, get_all_responses


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="RecoverEase Admin Dashboard",
    page_icon="📊",
    layout="wide"
)

create_database()


# ==========================================
# 2. ADMIN AUTHENTICATION
# ==========================================

st.title("🛡️ RecoverEase Admin Dashboard")

st.caption("Anonymous questionnaire analytics")

st.divider()

if "admin_logged_in" not in st.session_state:
    st.session_state["admin_logged_in"] = False


if not st.session_state["admin_logged_in"]:

    st.subheader("🔐 Admin Login")

    try:
        admin_password = st.secrets["ADMIN_PASSWORD"]

    except Exception:
        st.error(
            "Admin password is not configured. "
            "Check .streamlit/secrets.toml."
        )
        st.stop()

    with st.form("admin_login_form"):

        entered_password = st.text_input(
            "Enter admin password",
            type="password"
        )

        login_button = st.form_submit_button(
            "Login",
            use_container_width=True
        )

        if login_button:

            if hmac.compare_digest(
                entered_password,
                admin_password
            ):

                st.session_state["admin_logged_in"] = True

                st.rerun()

            else:

                st.error("Incorrect password.")

    st.stop()


# ==========================================
# 3. LOGOUT
# ==========================================

if st.sidebar.button("Logout"):

    st.session_state["admin_logged_in"] = False

    st.rerun()


# ==========================================
# 4. LOAD DATABASE
# ==========================================

records = get_all_responses()

columns = [
    "ID",
    "Problem",
    "Answer 1",
    "Answer 2",
    "Language",
    "Submitted At"
]

df = pd.DataFrame(
    records,
    columns=columns
)


# ==========================================
# 5. EMPTY DATABASE CHECK
# ==========================================

if df.empty:

    st.info(
        "No questionnaire submissions are available yet."
    )

    st.stop()


# ==========================================
# 6. DATA CLEANING
# ==========================================

issue_labels = {
    "password": "Password problem",
    "email": "Email problem",
    "phone": "Phone number problem",
    "login": "Login problem",
    "takeover": "Account hacked",
    "messages": "Suspicious messages",
    "disabled": "Disabled account",
    "unknown": "Other problem"
}

df["Problem"] = df["Problem"].map(
    lambda issue: issue_labels.get(
        issue,
        "Other problem"
    )
)

df["Submitted At"] = pd.to_datetime(
    df["Submitted At"],
    errors="coerce"
)


# ==========================================
# 7. SIDEBAR FILTERS
# ==========================================

st.sidebar.header("🔎 Dashboard Filters")

language_options = [
    "All Languages"
] + sorted(df["Language"].dropna().unique().tolist())

selected_language = st.sidebar.selectbox(
    "Filter by Language",
    language_options
)

problem_options = [
    "All Problems"
] + sorted(df["Problem"].dropna().unique().tolist())

selected_problem = st.sidebar.selectbox(
    "Filter by Problem",
    problem_options
)


# Apply filters
filtered_df = df.copy()

if selected_language != "All Languages":

    filtered_df = filtered_df[
        filtered_df["Language"] == selected_language
    ]

if selected_problem != "All Problems":

    filtered_df = filtered_df[
        filtered_df["Problem"] == selected_problem
    ]


# ==========================================
# 8. DASHBOARD OVERVIEW
# ==========================================

st.header("📊 Dashboard Overview")

total_responses = len(filtered_df)

unique_languages = filtered_df["Language"].nunique()

unique_problems = filtered_df["Problem"].nunique()

if total_responses > 0:

    most_common_problem = (
        filtered_df["Problem"].mode().iloc[0]
    )

else:

    most_common_problem = "No data"


col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Submissions",
    total_responses
)

col2.metric(
    "Languages Used",
    unique_languages
)

col3.metric(
    "Problem Categories",
    unique_problems
)

col4.metric(
    "Most Common Problem",
    most_common_problem
)


# ==========================================
# 9. PROBLEM DISTRIBUTION
# ==========================================

st.divider()

st.header("📌 Problem Distribution")

if not filtered_df.empty:

    problem_counts = filtered_df["Problem"].value_counts()

    problem_percentages = (
        problem_counts / len(filtered_df) * 100
    ).round(2)

    st.subheader("Problem-wise Submissions")

    st.bar_chart(problem_counts)

    st.subheader("Problem-wise Percentages")

    st.bar_chart(problem_percentages)

    st.dataframe(
        pd.DataFrame({
            "Problem": problem_counts.index,
            "Submissions": problem_counts.values,
            "Percentage": problem_percentages.values
        }),
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# 10. LANGUAGE ANALYSIS
# ==========================================

st.divider()

st.header("🌐 Language Analysis")

if not filtered_df.empty:

    language_counts = filtered_df["Language"].value_counts()

    st.bar_chart(language_counts)

    st.dataframe(
        language_counts.rename(
            "Submissions"
        ).reset_index(),
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# 11. QUESTIONNAIRE ANSWER ANALYSIS
# ==========================================

st.divider()

st.header("📝 Follow-up Answer Analysis")

answer_options = ["yes", "no", "unsure"]

answer_one_counts = (
    filtered_df["Answer 1"]
    .value_counts()
    .reindex(answer_options, fill_value=0)
)

answer_two_counts = (
    filtered_df["Answer 2"]
    .value_counts()
    .reindex(answer_options, fill_value=0)
)

answer_col1, answer_col2 = st.columns(2)

with answer_col1:

    st.subheader("Question 1 Answers")

    st.bar_chart(answer_one_counts)

with answer_col2:

    st.subheader("Question 2 Answers")

    st.bar_chart(answer_two_counts)


# ==========================================
# 12. SUBMISSION TREND
# ==========================================

st.divider()

st.header("📈 Submission Trends")

trend_df = filtered_df.dropna(
    subset=["Submitted At"]
).copy()

if not trend_df.empty:

    trend_df["Date"] = (
        trend_df["Submitted At"].dt.date
    )

    daily_counts = (
        trend_df.groupby("Date")
        .size()
        .rename("Submissions")
    )

    st.line_chart(daily_counts)

else:

    st.info("No valid submission dates available.")


# ==========================================
# 13. RECENT SUBMISSIONS
# ==========================================

st.divider()

st.header("🕒 Recent Submissions")

st.dataframe(
    filtered_df.head(20),
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 14. DOWNLOAD FILTERED DATA
# ==========================================

st.divider()

st.header("📥 Export Filtered Data")

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Filtered CSV",
    data=csv_data,
    file_name="recoverease_filtered_data.csv",
    mime="text/csv",
    use_container_width=True
)


# ==========================================
# 15. FOOTER
# ==========================================

st.divider()

st.caption(
    "RecoverEase Admin Dashboard | "
    "Anonymous questionnaire analytics"
)
