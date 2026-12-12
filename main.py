
from agents import function_tool
from dotenv import load_dotenv
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel
from pydantic import BaseModel
import asyncio
import os

# Load environment variables
load_dotenv()

# Connect to Groq API
client = AsyncOpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)

# Select AI model
model = OpenAIChatCompletionsModel(
    model="openai/gpt-oss-120b",
    openai_client=client
)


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
    model=model,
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
    """,
    model=model
)


# Agent 3: Research Agent
research_agent = Agent(
    name="Research Agent",
    instructions="""
    You explain academic topics in simple words.

    Summarize difficult concepts and provide examples.

    Suggest reliable sources students can explore.
    """,
    model=model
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
    ],
    model=model
)


# Run EduPilot
async def main():

    result = await Runner.run(
        coordinator,
        "Create a study plan for 5 subjects with 4 available study hours."
    )

    print("\n===== EDUPILOT RESPONSE =====\n")

    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
