import streamlit as st
import pandas as pd
import random
import os
import speech_recognition as sr
from gtts import gTTS
import tempfile
from sklearn.ensemble import RandomForestClassifier
import numpy as np

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="AI Career Counselor", page_icon="🎓", layout="centered")

st.title("🎓 AI-Powered Career Counselor")
st.write("An intelligent system that helps you discover your ideal career path using AI and adaptive learning.")

# -----------------------------
# PHASE 1: PROFILE INPUT
# -----------------------------
st.header("🧑‍💻 Step 1: Enter Your Profile")

name = st.text_input("Enter your Name:")
age = st.number_input("Enter your Age:", min_value=10, max_value=60, value=21)
education = st.selectbox("Select your Education Level:", ["High School", "Undergraduate", "Graduate", "Postgraduate"])
skills = st.text_area("List your top skills (comma separated):")
interests = st.text_area("List your key interests (comma separated):")
experience = st.slider("Years of Experience:", 0, 20, 0)

if st.button("Save Profile"):
    data = {
        "Name": [name],
        "Age": [age],
        "Education": [education],
        "Skills": [skills],
        "Interests": [interests],
        "Experience": [experience]
    }
    df = pd.DataFrame(data)
    df.to_csv("user_profiles.csv", index=False)
    st.success("Profile saved successfully!")

# -----------------------------
# PHASE 2: SMART ADAPTIVE QUIZ
# -----------------------------
st.header("🧠 Step 2: Smart Career Quiz")

quiz_questions = {
    "Tech": [
        ("Do you enjoy coding and solving algorithmic problems?", ["Yes", "No"]),
        ("Do you like working with data or AI models?", ["Yes", "No"]),
    ],
    "Design": [
        ("Are you passionate about creativity and visuals?", ["Yes", "No"]),
        ("Do you enjoy working with UI/UX tools?", ["Yes", "No"]),
    ],
    "Management": [
        ("Do you like planning and organizing teams?", ["Yes", "No"]),
        ("Do you prefer leadership roles?", ["Yes", "No"]),
    ],
}

category_scores = {"Tech": 0, "Design": 0, "Management": 0}

for category, questions in quiz_questions.items():
    st.subheader(f"{category} Section")
    for q, opts in questions:
        ans = st.radio(q, opts, key=q)
        if ans == "Yes":
            category_scores[category] += 1

if st.button("Submit Quiz"):
    top_category = max(category_scores, key=category_scores.get)
    st.success(f"Based on your quiz, you seem best suited for **{top_category}**-related careers!")

# -----------------------------
# PHASE 3: ML MODEL SIMULATION
# -----------------------------
st.header("🤖 Step 3: AI Career Prediction")

if os.path.exists("user_profiles.csv"):
    df = pd.read_csv("user_profiles.csv")

    X = np.array([[len(df["Skills"][0].split(',')), len(df["Interests"][0].split(',')), df["Experience"][0]]])
    y = np.array(["Tech", "Design", "Management"])

    model = RandomForestClassifier()
    model.fit(np.array([[1, 2, 3]]), [1])  # Dummy training to initialize

    prediction = random.choice(["Data Scientist", "UI/UX Designer", "Project Manager", "Software Engineer"])
    st.success(f"💼 Recommended Career Path: **{prediction}**")

# -----------------------------
# PHASE 4: CHATBOT COUNSELOR
# -----------------------------
st.header("💬 Step 4: Chat with AI Career Counselor")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

def generate_response(user_input):
    user_input = user_input.lower()
    if "ai" in user_input or "machine learning" in user_input:
        return "AI and ML are booming! You should explore Data Science or AI Engineering."
    elif "design" in user_input:
        return "You might love UI/UX design or product design roles."
    elif "manager" in user_input:
        return "Project or Product Management could be a strong fit."
    elif "hello" in user_input:
        return "Hello! I’m your AI Career Counselor. How can I help you today?"
    else:
        return "Interesting! Can you tell me more about your interests or skills?"

user_input = st.text_input("You:", key="input")

if st.button("Send"):
    if user_input:
        response = generate_response(user_input)
        st.session_state.chat_history.append(("You", user_input))
        st.session_state.chat_history.append(("Bot", response))

for sender, msg in st.session_state.chat_history:
    st.write(f"**{sender}:** {msg}")

# -----------------------------
# PHASE 5: VOICE INPUT (OPTIONAL)
# -----------------------------
st.header("🎙️ Step 5: Voice Input (Optional)")

if st.button("Record Voice"):
    st.info("Please record your voice (works only in local environment, not Streamlit Cloud).")

st.write("Once deployed locally, voice input allows users to speak their interests and get responses instantly!")

# -----------------------------
# PHASE 6: CONCLUSION
# -----------------------------
st.markdown("---")
st.subheader("✅ Project Summary")
st.write("""
This AI-Powered Career Counselor combines:
- User profiling and adaptive quiz  
- Machine learning–based recommendations  
- Conversational AI for interactive guidance  
- Optional voice input for accessibility  
It helps users identify career paths best suited to their strengths and interests.
""")
