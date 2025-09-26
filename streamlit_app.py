import streamlit as st

import requests

def fetch_questions(topic):
    try:
        response = requests.get(f"http://localhost:8000/questions?topic={topic}&limit=10")
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"❌ Failed to fetch questions: {e}")
        return []


def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

local_css("quiz_style.css")


# Define quiz topics
quiz_topics = {
    "Math Quiz": "Math",
    "General Knowledge Quiz": "GK",
    "Physics Quiz": "Physics",
    "Chemistry Quiz": "Chemistry"
}


# Initialize session state
if "topic" not in st.session_state:
    st.session_state.topic = None
    st.session_state.q_index = 0
    st.session_state.score = 0
    st.session_state.quiz_started = False
    st.session_state.quit_quiz = False

# Reset everything
def reset_quiz():
    st.session_state.q_index = 0
    st.session_state.score = 0
    st.session_state.quiz_started = False
    st.session_state.topic = None
    st.session_state.quit_quiz = False

# Restart current topic
def restart_topic():
    st.session_state.q_index = 0
    st.session_state.score = 0
    st.session_state.quit_quiz = False
    st.rerun()

# Quit quiz
def quit_quiz():
    st.session_state.quit_quiz = True
    st.rerun()

# Quiz runner
def run_quiz():
    questions = st.session_state.questions

    # Quit or Restart buttons (always visible)
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("🚪 Quit Quiz"):
            quit_quiz()
    with col2:
        if st.button("🔄 Restart Quiz"):
            restart_topic()

    if st.session_state.quit_quiz:
        st.warning(f"🚪 You quit the quiz.\nScore: {st.session_state.score}/{st.session_state.q_index}")
        if st.button("Start Over"):
            reset_quiz()
            st.rerun()
        return

    if st.session_state.q_index < len(questions):
        q = questions[st.session_state.q_index]
        st.subheader(f"Q{st.session_state.q_index + 1}: {q['question']}")
        choice = st.radio("Choose your answer:",options=[""] + q['options'],key=f"q{st.session_state.q_index}")


        if st.button("Submit Answer"):
            if choice=="":
                st.warning("⚠ Please select an option before submitting")
            else:
                if choice[0] == q['answer']:
                    st.success("✅ Correct")
                    st.session_state.score += 1
                else:
                    st.error("❌ Wrong")
                st.session_state.q_index += 1
                st.rerun()
    else:
        st.success(f"🎯 Quiz Completed! Final Score: {st.session_state.score}/{len(questions)}")
        if st.button("Start Over"):
            reset_quiz()
            st.rerun()

# Main app
def main():
    st.title("🧠 Welcome to the Quiz Game")

    if not st.session_state.quiz_started:
        topic = st.selectbox("Choose a topic:", list(quiz_topics.keys()))
        if st.button("Start Quiz"):
            st.session_state.topic = topic
            st.session_state.questions = fetch_questions(quiz_topics[topic])
            st.session_state.quiz_started = True
            st.rerun()

    else:
        run_quiz()

main()
