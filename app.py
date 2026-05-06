import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="RiseWork AI", layout="wide")

# ---------------- SESSION ----------------
if "page" not in st.session_state:
    st.session_state.page = "home"

# ---------------- HOME PAGE ----------------
if st.session_state.page == "home":

    st.markdown(
        "<h1 style='text-align:center; color:#6C2BD9;'>🌟 RiseWork AI</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<h3 style='text-align:center;'>Empowering Women with Smart Work Opportunities</h3>",
        unsafe_allow_html=True
    )

    st.write("")
    st.image("https://cdn-icons-png.flaticon.com/512/3771/3771518.png", width=200)

    st.write("")

    st.markdown("### 💡 Features")
    st.write("✔ Skill-based job recommendations")
    st.write("✔ Nearby job distance tracking")
    st.write("✔ Salary insights")
    st.write("✔ Health & stress monitoring")
    st.write("✔ Growth dashboard")

    st.write("")

    if st.button("🚀 Start Your Journey"):
        st.session_state.page = "dashboard"

# ---------------- DASHBOARD ----------------
elif st.session_state.page == "dashboard":

    # Title
    st.markdown(
        "<h1 style='color:#6C2BD9;'>📊 RiseWork AI Dashboard</h1>",
        unsafe_allow_html=True
    )

    # Sidebar
    st.sidebar.header("📝 User Details")

    name = st.sidebar.text_input("Enter Name")
    skill = st.sidebar.text_input("Enter Skill")

    location = st.sidebar.selectbox(
        "Select Location",
        ["Near Me", "Within 5 km", "Within 10 km", "Remote"]
    )

    work_type = st.sidebar.selectbox(
        "Work Type",
        ["Part-Time", "Full-Time", "Work From Home"]
    )

    st.sidebar.write("💡 Example Skills: Python, Design, Teaching")

    st.divider()

    # Greeting
    if name:
        st.success(f"👋 Welcome, {name}!")

    # Metrics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("💰 Income", "₹15,000", "+10%")
    col2.metric("💼 Jobs Applied", "6", "+2")
    col3.metric("📈 Skill Growth", "75%", "+12%")
    col4.metric("❤️ Health Score", "80%", "+5%")

    st.divider()

    # ---------------- JOBS ----------------
    st.subheader("💼 Smart Job Recommendations")

    if skill:
        skill_lower = skill.lower()

        if "python" in skill_lower:
            jobs = ["Python Developer", "Data Analyst", "Backend Developer"]

        elif "design" in skill_lower:
            jobs = ["Graphic Designer", "UI/UX Designer", "Freelancer"]

        elif "teaching" in skill_lower:
            jobs = ["Online Tutor", "Home Tutor"]

        elif "marketing" in skill_lower:
            jobs = ["Digital Marketer", "SEO Specialist"]

        else:
            jobs = ["Data Entry", "Virtual Assistant"]

        for job in jobs:
            distance = random.randint(1, 10)
            salary = random.randint(8000, 30000)

            st.markdown(f"""
            🔹 **{job}**
            - 📍 Distance: {distance} km
            - 💰 Salary: ₹{salary}/month
            - 🕒 Type: {work_type}
            """)

    else:
        st.warning("Enter skill to see jobs")

    st.divider()

    # ---------------- CHART ----------------
    st.subheader("📊 Skill Progress")

    data = pd.DataFrame({
        "Skills": ["Communication", "Design", "Typing", "Marketing"],
        "Progress": [80, 65, 70, 60]
    })

    st.bar_chart(data.set_index("Skills"))

    st.divider()

    # ---------------- HEALTH ----------------
    st.subheader("❤️ Health & Stress Tracker")

    stress = st.slider("Stress Level", 0, 100, 40)
    sleep = st.slider("Sleep Hours", 0, 10, 7)

    if stress < 40 and sleep >= 7:
        st.success("✅ Healthy Work-Life Balance")
    elif stress < 70:
        st.warning("⚠ Moderate Stress - Take breaks")
    else:
        st.error("❗ High Stress - Need rest")

    st.divider()

    # ---------------- BACK BUTTON ----------------
    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"