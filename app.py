
import streamlit as st
import asyncio
from main import coordinator

st.set_page_config(
    page_title="EduPilot",
    page_icon="🎓",
    layout="wide"
)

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
            with st.spinner("EduPilot is thinking..."):
                result = asyncio.run(
                    __import__("agents").Runner.run(
                        coordinator, prompt
                    )
                )
                response = str(result.final_output)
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
        with st.spinner("Creating your study plan..."):
            prompt = (
                f"Create a study plan for {subjects} subjects "
                f"with {hours} available study hours."
            )
            result = asyncio.run(
                __import__("agents").Runner.run(coordinator, prompt)
            )
            st.markdown(str(result.final_output))

elif option == "Quiz Generator":
    st.header("📝 Quiz Generator")
    topic = st.text_input("Enter your quiz topic")

    if st.button("Generate Quiz"):
        if topic.strip():
            with st.spinner("Generating quiz..."):
                result = asyncio.run(
                    __import__("agents").Runner.run(
                        coordinator,
                        f"Create a multiple-choice quiz about {topic}."
                    )
                )
                st.markdown(str(result.final_output))
        else:
            st.warning("Please enter a topic.")

elif option == "Research Assistant":
    st.header("🔍 Research Assistant")
    topic = st.text_area("Enter an academic topic")

    if st.button("Research Topic"):
        if topic.strip():
            with st.spinner("Researching..."):
                result = asyncio.run(
                    __import__("agents").Runner.run(
                        coordinator,
                        f"Explain this academic topic: {topic}"
                    )
                )
                st.markdown(str(result.final_output))
        else:
            st.warning("Please enter a topic.")
