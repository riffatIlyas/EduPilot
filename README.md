# 🎓 EduPilot — AI-Powered Student Academic Assistant

EduPilot is an AI-powered academic assistant designed to help students learn smarter, organize their study time, practice through quizzes, and understand academic topics in simple language.

Built with Python, the OpenAI Agents SDK, Groq API, and Streamlit, EduPilot uses a multi-agent architecture to route student requests to specialized AI agents.

## 🌐 Live Demo

Try EduPilot Online:

[Launch EduPilot Web App](https://edupilot-hdfih7nh4gsdjhtmlue5ut.streamlit.app/)

## ✨ Features

### 💬 AI Academic Assistant
- Ask academic questions in natural language.
- Get simple and understandable explanations.
- Receive help with concepts, examples, and study-related queries.
- Uses a Coordinator Agent to route requests to appropriate specialists.

### 📚 Study Planner
- Generate study plans based on subjects and available study hours.
- Organize study time across multiple subjects.
- Create structured study schedules.
- Includes a function tool for calculating study hours.

### 📝 Quiz Generator
- Generate educational quizzes on selected topics.
- Create multiple-choice questions.
- Support exam preparation and concept revision.

### 🔍 Research Assistant
- Explain difficult academic concepts in simple words.
- Summarize topics for easier understanding.
- Provide educational explanations and examples.

## 🧠 System Architecture

EduPilot follows a multi-agent architecture using the OpenAI Agents SDK.

```text
                  Student Request
                        |
                        v
             +---------------------+
             | EduPilot Coordinator|
             |     Main Agent     |
             +---------------------+
                        |
          Understands Student Request
                        |
        +---------------+---------------+
        |               |               |
        v               v               v
+---------------+ +-------------+ +--------------+
| Study Planner | | Quiz Agent | | Research Agent|
|     Agent     | |             | |              |
+---------------+ +-------------+ +--------------+
        |               |               |
        v               v               v
 Study Schedule     Quiz Questions   Topic Explanation
        |
        v
 Study Hours Calculation Tool

             AI Response
                  |
                  v
             Streamlit UI
                  |
                  v
             Student Output
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Coordinator Agent | Understands requests and selects the appropriate specialist |
| Study Planner Agent | Generates structured study plans |
| Quiz Agent | Creates educational quizzes |
| Research Agent | Explains and summarizes academic topics |
| Function Tool | Calculates study hours per subject |
| Pydantic Schema | Defines the structure of study-plan output |
| Streamlit | Provides the interactive web interface |
| Groq API | Provides access to the AI model |

## 🔄 Agent Workflow

1. Student enters a request through the Streamlit interface.
2. The Coordinator Agent analyzes the request.
3. The appropriate specialist agent is called as a tool.
4. The specialist processes the request using its instructions and available tools.
5. The response is returned to the Coordinator.
6. EduPilot displays the generated response in the UI.

## 📁 Project Structure

```text
EduPilot/
│
├── app.py
│   └── Streamlit Web UI
│       ├── AI Assistant
│       ├── Study Planner
│       ├── Quiz Generator
│       └── Research Assistant
│
├── main.py
│   ├── Groq API Client Configuration
│   ├── AI Model Configuration
│   ├── StudyPlanOutput Pydantic Schema
│   ├── calculate_study_hours Function Tool
│   ├── Study Planner Agent
│   ├── Quiz Agent
│   ├── Research Agent
│   ├── Specialist Agent Tools
│   └── EduPilot Coordinator
│
├── requirements.txt
│   └── Python Dependencies
│
├── .env.example
│   └── Environment Variable Template
│
├── .gitignore
│   └── Files Excluded From Git
│
└── README.md
    └── Project Documentation
```

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web interface |
| OpenAI Agents SDK | Agent creation and orchestration |
| Groq API | AI model access |
| OpenAI-Compatible API | Model client configuration |
| Pydantic | Structured study-plan output schema |
| Python-dotenv | Environment variable management |
| Asyncio | Asynchronous agent execution |
| Git & GitHub | Version control and source code hosting |
| Streamlit Community Cloud | Web app deployment |

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/riffatIlyas/EduPilot.git
cd EduPilot
```

### 2. Create a Virtual Environment

For Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```powershell
Copy-Item .env.example .env
```

Open `.env` and configure your Groq API credentials:

```env
OPENAI_API_KEY=your_groq_api_key
OPENAI_BASE_URL=https://api.groq.com/openai/v1
```

Get your API key from:

[Groq Console](https://console.groq.com/)

Important: Never commit your actual `.env` file or API key to GitHub.

### 5. Run EduPilot

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## 🖥️ Application Interface

EduPilot provides a simple and interactive Streamlit interface with four academic assistance features:

- AI Academic Assistant
- Study Planner
- Quiz Generator
- Research Assistant

Students can select a feature from the sidebar and interact with the AI through the web interface.

## 🚀 Deployment

EduPilot is deployed using Streamlit Community Cloud.

Live Application:

[https://edupilot-hdfih7nh4gsdjhtmlue5ut.streamlit.app/](https://edupilot-hdfih7nh4gsdjhtmlue5ut.streamlit.app/)

The application can be accessed through a web browser without installing Python or running the project locally.

## 🔐 Configuration & Security

- API credentials are loaded through environment variables.
- `.env` is excluded from version control.
- `.env.example` provides a configuration template without real secrets.
- Actual API keys should be stored securely in local environment variables or deployment secrets.

### Deploying to Streamlit Community Cloud

`.env` is intentionally not committed, so a deployed app has no local
credentials. Add the key in the **Streamlit Cloud dashboard** under
*Settings → Secrets* using TOML format:

```toml
OPENAI_API_KEY = "gsk_your_groq_api_key_here"
OPENAI_BASE_URL = "https://api.groq.com/openai/v1"
```

`app.py` copies these values into the process environment at startup, so
`main.py` can read them the same way it reads `.env` locally. Pasting the key
anywhere else (for example into the repository or a `.env` file that is never
committed) will not reach the deployed app.

## 📌 Current Project Scope

EduPilot currently provides AI-powered academic assistance, specialist agents, a study-hours calculation tool, a Streamlit interface, and a deployed web application.

Features such as persistent database-backed chat history, user authentication, live web research, and full academic safety guardrails are not part of the current implementation.

## 👩‍💻 Developer

Riffat Ilyas

BS Computer Science Undergraduate

GitHub: [riffatIlyas](https://github.com/riffatIlyas)

## 🎯 Project Vision

EduPilot aims to make academic learning more organized, accessible, and understandable through AI-powered student assistance.

EduPilot — Learn Smarter with AI.
