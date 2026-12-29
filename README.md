# PersonalOS

**Your Life. Your System.**

PersonalOS is a locally hosted personal productivity and life-management application designed to bring academics, fitness, habits, sleep tracking, and AI assistance into one unified dashboard.

## Features

- **Dashboard:** Overview of personal activities and progress.
- **Academics:** Manage subjects, assignments, exams, and quizzes.
- **Task Management:** Create, update, complete, and delete tasks.
- **Fitness Tracking:** Record workouts, durations, and activity history.
- **Habit Tracking:** Track daily habits and completion.
- **Sleep Tracking:** Log sleep duration and wake-up times.
- **AI Assistant:** Chat with a locally running AI model using Ollama.
- **Database Integration:** Store application records locally using SQLite.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API |
| SQLAlchemy | Database ORM |
| SQLite | Local database |
| HTML, CSS, JavaScript | Frontend |
| Ollama | Local AI inference |
| Llama 3.2 (1B) | AI language model |

## Project Structure

```text
PersonalAI/
├── main.py
├── models.py
├── database.py
├── ai.py
├── requirements.txt
├── .gitignore
├── README.md
└── static/
    └── index.html
```

## Getting Started

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd PersonalAI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Ollama

Download and install Ollama from:

https://ollama.com/

Pull the required model:

```bash
ollama pull llama3.2:1b
```

Make sure Ollama is running before using the AI assistant.

### 6. Start PersonalOS

```bash
uvicorn main:app --reload
```

Open the application:

**PersonalOS:** http://127.0.0.1:8000/app/index.html

**API Documentation:** http://127.0.0.1:8000/docs

## AI Integration

PersonalOS uses Ollama to run a language model locally rather than relying on a paid external AI API.

The assistant can access application records through the backend to answer questions about academics, fitness, habits, and sleep.

## Data and Privacy

PersonalOS uses a local SQLite database. Application records are stored locally rather than automatically uploaded to a remote database.

The AI model runs locally through Ollama. This does not mean every application component is automatically private; review any external services or integrations before using sensitive data.

## Future Improvements

- Advanced productivity analytics
- Habit streaks and progress insights
- Smart reminders
- AI-generated daily planning
- Weekly and monthly reports
- Improved visualisations
- Responsive mobile interface

## Author

Developed as a personal project to explore full-stack development, database management, and local AI integration.