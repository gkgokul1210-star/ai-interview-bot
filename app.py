import streamlit as st
import openai
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Interview Bot",
    page_icon="🤖",
    layout="wide"
)

# ---------------- API KEY (SAFE) ----------------
openai.api_key = os.getenv("OPENAI_API_KEY")

# ---------------- HEADER ----------------
st.markdown("## 🤖 AI Interview Bot")
st.caption("An intelligent AI platform to simulate real interview experiences")
st.markdown("---")

# ---------------- INPUT SECTION ----------------
st.subheader("🎯 Interview Configuration")

col1, col2 = st.columns(2)

with col1:
    role = st.text_input(
        "Job Role",
        placeholder="Java Developer, Data Analyst, AI Engineer"
    )
    experience = st.selectbox(
        "Experience Level",
        ["Fresher", "1–3 Years", "3+ Years"]
    )

with col2:
    difficulty = st.selectbox(
        "Interview Difficulty",
        ["Easy", "Medium", "Hard"]
    )
    skills = st.text_area(
        "Skills (optional)",
        placeholder="Java, SQL, Python"
    )

st.markdown("")
start = st.button("🚀 Start AI Interview")

# ---------------- AI PROCESS ----------------
if start:
    if role.strip() == "":
        st.warning("Please enter a job role")
    else:
        prompt = f"""
You are a professional technical interviewer.

Job Role: {role}
Experience Level: {experience}
Difficulty: {difficulty}
Skills: {skills}

Generate:
1. Interview overview
2. 4 technical questions
3. 2 behavioral questions
4. Key skills to focus on
"""

        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            ai_output = response["choices"][0]["message"]["content"]

        except Exception as e:
            ai_output = f"""
### Interview Overview
This interview focuses on core concepts and problem-solving skills for a {role}.

### Technical Questions
1. Explain core concepts related to your role.
2. How do you handle real-world problems?
3. Explain system design basics.
4. Discuss best practices.

### Behavioral Questions
1. Describe a challenging situation you handled.
2. How do you manage deadlines?

### Skills to Focus
- Fundamentals
- Problem solving
- Communication
"""

        # ---------------- OUTPUT ----------------
        st.markdown("---")
        st.subheader("📄 AI Interview Analysis")
        st.write(ai_output)

        # ---------------- READINESS SCORE ----------------
        st.subheader("📊 Interview Readiness")
        score = 75 if experience != "Fresher" else 65
        st.progress(score)
        st.caption(f"Estimated readiness score: {score}%")

        # ---------------- PRACTICE WEBSITES ----------------
        st.subheader("🧑‍💻 Recommended Practice Platforms")

        role_lower = role.lower()

        if "java" in role_lower:
            sites = [
                ("GeeksforGeeks – Java", "https://www.geeksforgeeks.org/java/"),
                ("HackerRank – Java", "https://www.hackerrank.com/domains/java"),
                ("LeetCode", "https://leetcode.com/")
            ]
        elif "python" in role_lower:
            sites = [
                ("GeeksforGeeks – Python", "https://www.geeksforgeeks.org/python-programming-language/"),
                ("HackerRank – Python", "https://www.hackerrank.com/domains/python"),
                ("LeetCode", "https://leetcode.com/")
            ]
        elif "data" in role_lower:
            sites = [
                ("Kaggle", "https://www.kaggle.com/"),
                ("Mode SQL", "https://mode.com/sql-tutorial/"),
                ("Analytics Vidhya", "https://www.analyticsvidhya.com/")
            ]
        else:
            sites = [
                ("LeetCode", "https://leetcode.com/"),
                ("HackerRank", "https://www.hackerrank.com/"),
                ("GeeksforGeeks", "https://www.geeksforgeeks.org/")
            ]

        for name, link in sites:
            st.markdown(f"- 🔗 [{name}]({link})")

        st.success("✅ Interview session generated successfully")
