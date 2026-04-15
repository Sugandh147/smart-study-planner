import streamlit as st
from scheduler import generate_plan
from progress import adjust_plan
from utils import save_data, load_data
from ai import get_ai_suggestions
from datetime import datetime
import matplotlib.pyplot as plt

st.set_page_config(page_title="Smart Study Planner", layout="wide")

# 🎨 UI Styling
st.markdown("""
<style>
body { background-color: #0f172a; }
.block-container { padding: 2rem; }
.card {
    background: rgba(30, 41, 59, 0.8);
    padding: 15px;
    border-radius: 15px;
    margin-bottom: 10px;
}
.stButton>button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# 🧠 HEADER
st.title("🧠 Smart Study Planner")
st.caption("Your intelligent study companion 🚀")

# 📊 LOAD DATA
data = load_data()
completed = st.session_state.get("completed", 0)

# 📈 METRICS
if data:
    total = sum(t["lectures"] for d in data for t in d["tasks"])
    days_left = len(data)

    col1, col2, col3 = st.columns(3)
    col1.metric("📘 Total", total)
    col2.metric("✅ Completed", completed)
    col3.metric("📅 Days", days_left)

    if total > 0:
        st.progress(completed / total)

    # 🤖 AI Suggestions
    st.subheader("🤖 Smart Suggestions")
    suggestions = get_ai_suggestions(total, completed, days_left)

    for s in suggestions:
        st.info(s)

st.markdown("---")

# 🧱 LAYOUT
left, right = st.columns([1, 1])

# 📥 INPUT
with left:
    st.subheader("📥 Create Plan")

    subjects = []
    num_subjects = st.number_input("Subjects", 1, 10, 2)

    for i in range(num_subjects):
        st.markdown(f"### Subject {i+1}")
        name = st.text_input("Name", key=f"name{i}")
        lectures = st.number_input("Lectures", 1, key=f"lec{i}")
        difficulty = st.selectbox("Difficulty", ["Easy", "Medium", "Hard"], key=f"diff{i}")

        subjects.append({
            "name": name.strip(),
            "lectures": lectures,
            "difficulty": difficulty
        })

    exam_date = st.date_input("📅 Exam Date")
    hours_per_day = st.slider("⏳ Hours/Day", 1, 12, 5)

    if st.button("🚀 Generate Plan"):
        plan = generate_plan(subjects, str(exam_date), hours_per_day)
        save_data(plan)
        st.session_state["completed"] = 0
        st.success("Plan Generated!")
        st.rerun()

    if st.button("🗑 Reset Plan"):
        save_data([])
        st.session_state["completed"] = 0
        st.rerun()

# 📊 OUTPUT
with right:
    st.subheader("📊 Dashboard")

    data = load_data()

    if not data:
        st.info("No plan yet.")
    else:
        completed_count = 0
        daily_totals = []
        daily_done = []

        for i, day in enumerate(data):
            with st.expander(f"📅 {day['day']}"):

                total_day = sum(t["lectures"] for t in day["tasks"])
                done_day = 0

                for j, task in enumerate(day["tasks"]):
                    key = f"chk_{i}_{j}"

                    done = st.checkbox(
                        f"{task['subject']} → {task['lectures']}",
                        key=key
                    )

                    if done:
                        done_day += task["lectures"]

                daily_totals.append(total_day)
                daily_done.append(done_day)

                if total_day > 0:
                    st.progress(done_day / total_day)

                completed_count += done_day

        st.session_state["completed"] = completed_count

        # 📊 CHART
        st.subheader("📈 Progress Analytics")

        fig, ax = plt.subplots()
        ax.plot(daily_totals, label="Planned")
        ax.plot(daily_done, label="Completed")
        ax.legend()

        st.pyplot(fig)

        st.markdown("---")

        # ⚡ BACKLOG FIX
        st.subheader("⚡ Missed a Day?")
        missed_day = st.number_input("Day", 1, len(data))

        if st.button("🔄 Adjust Plan"):
            updated = adjust_plan(data, missed_day - 1)
            save_data(updated)
            st.success("Plan Updated!")
            st.rerun()