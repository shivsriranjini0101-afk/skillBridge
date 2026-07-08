import streamlit as st
import pandas as pd
from careers import career_data
from ai_engine import (
    calculate_job_readiness,
    get_placement_tips,
    get_skill_gap
)
from database import save_student, create_table
from certifications import get_certifications

create_table()

st.set_page_config(
    page_title="SkillBridge",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 SkillBridge")
st.subheader(
    "Intelligent Skill Gap Analysis and Career Development Recommendation System Using AI"
)

st.divider()

# ---------------- STUDENT DETAILS ----------------

st.header("👨‍🎓 Student Registration")

name = st.text_input("Enter Name")
age = st.number_input("Enter Age", 18, 40)

degree = st.selectbox(
    "Degree",
    ["BCA", "BSc CS", "BCom", "BBA", "MCA"]
)

email = st.text_input("Email")

st.divider()

# ---------------- SKILLS ----------------

st.header("🛠 Select Your Skills")

skills = st.multiselect(
    "Choose your skills",
    [
        "Python",
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Machine Learning",
        "Deep Learning",
        "SQL",
        "Pandas",
        "Statistics",
        "Data Structures"
    ]
)

projects = st.slider("Projects Completed", 0, 10, 1)
certificates = st.slider("Certificates Completed", 0, 10, 1)

st.divider()

# ---------------- CAREER ----------------

career = st.selectbox(
    "Career Interest",
    list(career_data.keys())
)

if st.button("🚀 Analyze My Career"):

    if (
        not name.strip()
        or not email.strip()
        or len(skills) == 0
    ):
        st.error("Please fill all details!")
        st.stop()

    st.success(f"Welcome {name}! 🎉")

    missing_skills = get_skill_gap(career, skills)

    st.header("❌ Skill Gap Analysis")

    if missing_skills:
        for skill in missing_skills:
            st.write("🔴", skill)
    else:
        st.success("No Skill Gap Found 🎉")

    st.header("📚 Recommended Courses")

    for course in career_data[career]["courses"]:
        st.write("📌", course)

    st.header("🏆 Certifications")

    for cert in career_data[career]["certifications"]:
        st.write("✅", cert)

    st.header("🌍 Free Learning Platforms")

    for site, link in career_data[career]["free_platforms"].items():
        st.markdown(f"- [{site}]({link})")

    st.header("💎 Paid Learning Platforms")

    for site, link in career_data[career]["paid_platforms"].items():
        st.markdown(f"- [{site}]({link})")

    st.header("🗺 Career Roadmap")

    for step in career_data[career]["roadmap"]:
        st.write("➡️", step)
            # ---------------- AGE BASED SKILL GAP ----------------

    if age >= 30 and len(skills) < 8:
        st.error("🚨 Major Skill Gap Detected!")

    elif age >= 25 and len(skills) < 5:
        st.warning("⚠️ Skill Gap Detected!")

    else:
        st.success("✅ Your Skill Profile Looks Good!")

    # ---------------- JOB READINESS SCORE ----------------

    score = calculate_job_readiness(
        len(skills),
        certificates,
        projects
    )

    st.header("📈 Job Readiness Score")

    st.progress(score / 100)

    st.success(f"Your Job Readiness Score: {score}%")

    # ---------------- PLACEMENT TIPS ----------------

    st.header("💼 Placement Tips")

    tips = get_placement_tips(score)

    for tip in tips:
        st.write("✅", tip)

    # ---------------- PLACEMENT PROBABILITY ----------------

    st.header("🎯 Placement Probability")

    st.progress(score / 100)

    st.info(f"Estimated Placement Probability : {score}%")

    # ---------------- CANDIDATE RANK ----------------

    st.header("🏆 Candidate Ranking")

    if score >= 90:
        st.success("🥇 Gold Candidate")

    elif score >= 75:
        st.info("🥈 Silver Candidate")

    elif score >= 60:
        st.warning("🥉 Bronze Candidate")

    else:
        st.error("🔧 Needs Improvement")

    # ---------------- CAREER READINESS BADGE ----------------

    st.header("⭐ Career Readiness Badge")

    if score >= 85:
        st.balloons()
        st.success("🚀 Industry Ready")

    elif score >= 70:
        st.info("💼 Placement Ready")

    else:
        st.warning("📚 Keep Learning")

    # ---------------- EXTRA CERTIFICATIONS ----------------

    st.header("🎓 Suggested Certifications")

    courses = get_certifications(career)

    for course in courses:
        st.write("📘", course)

    # ---------------- SKILL CHART ----------------

    st.header("📊 Skill Progress")

    chart = pd.DataFrame(
        {
            "Category": [
                "Skills",
                "Projects",
                "Certificates"
            ],
            "Value": [
                len(skills),
                projects,
                certificates
            ]
        }
    )

    st.bar_chart(chart.set_index("Category"))

    # ---------------- SAVE ----------------

    save_student(
        name,
        age,
        degree,
        email,
        career,
        score
    )

    st.success("💾 Student data saved successfully!")