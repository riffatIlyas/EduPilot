import asyncio
import os

import streamlit as st

st.set_page_config(
    page_title="EduPilot",
    page_icon="🎓",
    layout="wide"
)

# When deployed, .env is not committed, so credentials normally live in the
# Streamlit Cloud "Secrets" panel. Those are exposed via st.secrets, not as
# environment variables, so copy them across before main.py reads them.
try:
    for _name in ("OPENAI_API_KEY", "OPENAI_BASE_URL"):
        if not os.getenv(_name) and _name in st.secrets:
            os.environ[_name] = str(st.secrets[_name])
except Exception:
    # No secrets file configured; local .env is used instead.
    pass

from main import run_edupilot  # noqa: E402

st.title("🎓 EduPilot")
st.subheader("Your AI-Powered Academic Assistant")

st.sidebar.title("EduPilot Menu")

option = st.sidebar.radio(
    "Choose a feature",
    [
        "AI Assistant",
        "Study Planner",
        "Quiz Generator",
        "Research Assistant"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Learn Smarter with EduPilot")


def generate(prompt: str, spinner_text: str) -> str | None:
    """Run a prompt and surface failures as a readable message.

    Each call gets its own event loop and its own API client, which is what
    keeps repeated Streamlit reruns from reusing a closed event loop.
    """
    try:
        with st.spinner(spinner_text):
            return asyncio.run(run_edupilot(prompt))
    except Exception as exc:
        st.error(f"EduPilot could not reach the AI service: {exc}")
        return None


if "messages" not in st.session_state:
    st.session_state.messages = []

if option == "AI Assistant":
    st.header("💬 AI Academic Assistant")
    st.write("Ask anything about your studies.")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input("Ask your academic question...")

    if prompt:
        st.session_state.messages.append(
            {"role": "user", "content": prompt}
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            response = generate(prompt, "EduPilot is thinking...")

            if response is not None:
                st.markdown(response)
                st.session_state.messages.append(
                    {"role": "assistant", "content": response}
                )

elif option == "Study Planner":
    st.header("📚 Study Planner")
    st.write("Generate a personalized study plan.")

    subjects = st.number_input(
        "Number of subjects", min_value=1, max_value=15, value=5
    )

    hours = st.number_input(
        "Available study hours", min_value=1, max_value=24, value=4
    )

    if st.button("Generate Study Plan"):
        prompt = (
            f"Create a study plan for {subjects} subjects "
            f"with {hours} available study hours."
        )
        response = generate(prompt, "Creating your study plan...")

        if response is not None:
            st.markdown(response)

elif option == "Quiz Generator":
    st.header("📝 Quiz Generator")
    topic = st.text_input("Enter your quiz topic")

    if st.button("Generate Quiz"):
        if topic.strip():
            response = generate(
                f"Create a multiple-choice quiz about {topic}.",
                "Generating quiz...",
            )

            if response is not None:
                st.markdown(response)
        else:
            st.warning("Please enter a topic.")

elif option == "Research Assistant":
    st.header("🔍 Research Assistant")
    topic = st.text_area("Enter an academic topic")

    if st.button("Research Topic"):
        if topic.strip():
            response = generate(
                f"Explain this academic topic: {topic}",
                "Researching...",
            )

            if response is not None:
                st.markdown(response)
        else:
            st.warning("Please enter a topic.")
