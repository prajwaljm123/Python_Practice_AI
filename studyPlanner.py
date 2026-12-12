import os

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai.errors import APIError


load_dotenv()


def build_study_plan(subjects: list[str], available_minutes: int, difficulty: str) -> str:
    prompt = f"""
Create a practical daily study plan using these details:
- Subjects: {", ".join(subjects)}
- Available study time today: {available_minutes} minutes
- Overall difficulty: {difficulty}

Return no more than 5 short lines. Use exactly these labels, one per line:
Daily schedule: allocate the available time across every subject, with durations.
Learning approach: give a brief approach suited to the difficulty.
Revision: set aside a specific amount of time and say what to review.
Resources: name useful, credible learning resources for these subjects.
Next review: suggest when to revisit today's material.
Keep each line concise and do not add an introduction or conclusion.
"""
    client = genai.Client()
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt,
    )
    if not response.text:
        raise ValueError("The study planner returned an empty response.")

    lines = [line.strip() for line in response.text.splitlines() if line.strip()]
    return "\n".join(lines[:5])


st.set_page_config(page_title="Study Planner", page_icon="📚")
st.title("Daily Study Planner")
st.write("Create a focused daily schedule with revision time and learning resources.")

with st.form("study_planner_form"):
    subjects_input = st.text_input(
        "Subjects",
        placeholder="For example: Biology, Algebra, History",
        help="Separate subjects with commas.",
    )
    available_minutes = st.slider(
        "Available study time",
        min_value=30,
        max_value=720,
        value=180,
        step=30,
        format="%d minutes",
    )
    difficulty = st.selectbox("Overall difficulty", ["Easy", "Medium", "Hard"])
    submitted = st.form_submit_button("Generate my schedule")

if submitted:
    subjects = list(dict.fromkeys(
        subject.strip() for subject in subjects_input.split(",") if subject.strip()
    ))
    if not subjects:
        st.error("Enter at least one subject.")
    elif not os.getenv("GEMINI_API_KEY") and not os.getenv("GOOGLE_API_KEY"):
        st.error("Set GEMINI_API_KEY or GOOGLE_API_KEY in your .env file to generate a plan.")
    else:
        try:
            study_plan = build_study_plan(subjects, available_minutes, difficulty)
        except APIError:
            st.error("The Gemini API could not generate a plan. Check your API key and try again.")
        except ValueError as error:
            st.error(str(error))
        else:
            st.subheader("Your plan")
            st.markdown(study_plan)
