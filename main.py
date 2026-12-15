
from agents import function_tool
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    set_tracing_disabled,
)
from pydantic import BaseModel
import asyncio
import os

# Load environment variables
load_dotenv()

# This app talks to Groq, not OpenAI. The Agents SDK otherwise tries to
# upload traces to api.openai.com with the Groq key, which spams 401s.
set_tracing_disabled(True)

# Groq configuration
DEFAULT_BASE_URL = "https://api.groq.com/openai/v1"
MODEL_NAME = "openai/gpt-oss-120b"


def build_model() -> tuple[OpenAIChatCompletionsModel, AsyncOpenAI]:
    """Create a fresh model + client for the current event loop.

    An AsyncOpenAI client keeps connections bound to the event loop that
    created them. Streamlit runs every interaction in a new loop, so a
    module-level client ends up reusing sockets from a closed loop and
    fails with "RuntimeError: Event loop is closed". Building the client
    inside the run avoids that entirely.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is not set. Add it to your .env file, or to "
            "your Streamlit secrets when deployed."
        )

    client = AsyncOpenAI(
        api_key=api_key,
        base_url=os.getenv("OPENAI_BASE_URL") or DEFAULT_BASE_URL,
    )

    model = OpenAIChatCompletionsModel(
        model=MODEL_NAME,
        openai_client=client,
    )

    return model, client


# Pydantic Structured Output
class StudyPlanOutput(BaseModel):
    title: str
    subjects: list[str]
    hours_per_subject: float
    total_study_hours: float
    study_tips: list[str]


# Tool: Calculate study hours
@function_tool
def calculate_study_hours(available_hours: float, subjects: int) -> str:
    """Calculate study hours available for each subject."""

    if subjects <= 0:
        return "Subjects must be greater than zero."

    hours_per_subject = available_hours / subjects

    return f"Each subject gets approximately {hours_per_subject:.2f} study hours."


# Agent 1: Study Planner
study_planner = Agent(
    name="Study Planner",
    instructions="""
    You create simple and realistic study plans for students.

    Ask about subjects, deadlines, and available time when needed.

    Use calculate_study_hours to calculate time per subject.

    Make a clear study plan with a simple timetable.

    Return structured output containing:
    title, subjects, hours_per_subject,
    total_study_hours, and study_tips.
    """,
    tools=[calculate_study_hours],
    output_type=StudyPlanOutput
)


# Agent 2: Quiz Agent
quiz_agent = Agent(
    name="Quiz Agent",
    instructions="""
    You create educational quizzes for students.

    Provide questions, multiple choice options,
    correct answers, and short explanations.

    Keep quizzes simple and educational.
    """
)


# Agent 3: Research Agent
research_agent = Agent(
    name="Research Agent",
    instructions="""
    You explain academic topics in simple words.

    Summarize difficult concepts and provide examples.

    Suggest reliable sources students can explore.
    """
)


# Convert specialist agents into tools
study_planner_tool = study_planner.as_tool(
    tool_name="create_study_plan",
    tool_description="Create a structured study plan for a student."
)

quiz_agent_tool = quiz_agent.as_tool(
    tool_name="create_quiz",
    tool_description="Create educational quizzes and practice questions."
)

research_agent_tool = research_agent.as_tool(
    tool_name="research_academic_topic",
    tool_description="Explain academic topics and summarize research."
)


# Main Coordinator Agent
coordinator = Agent(
    name="EduPilot Coordinator",
    instructions="""
    You are EduPilot, a student academic assistant.

    Understand the student's request and call
    the appropriate specialist tool.

    Use create_study_plan for study schedules
    and time management.

    Use create_quiz for quizzes and exam practice.

    Use research_academic_topic for explanations
    and academic research.

    Always help students in simple and clear language.
    """,
    tools=[
        study_planner_tool,
        quiz_agent_tool,
        research_agent_tool
    ]
)


# Single entry point used by both the CLI and the Streamlit UI.
async def run_edupilot(prompt: str) -> str:
    """Run the coordinator against a prompt and return the text response.

    A fresh client is built for this event loop and closed afterwards, so
    repeated calls (e.g. Streamlit reruns) never reuse a dead loop.
    """
    model, client = build_model()

    try:
        result = await Runner.run(
            coordinator,
            prompt,
            run_config=RunConfig(model=model, tracing_disabled=True),
        )
        return str(result.final_output)
    finally:
        await client.close()


# Run EduPilot from the command line
async def main():
    response = await run_edupilot(
        "Create a study plan for 5 subjects with 4 available study hours."
    )

    print("\n===== EDUPILOT RESPONSE =====\n")

    print(response)


if __name__ == "__main__":
    asyncio.run(main())
