
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from ai import ask_ai
import models
from database import engine, SessionLocal
from fastapi.staticfiles import StaticFiles

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Personal AI Assistant")
app.mount("/app", StaticFiles(directory="static", html=True), name="static")

# Database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Personal AI is running!",
        "status": "online"
    }


# Health check
@app.get("/health")
def health():
    return {"status": "healthy"}


# View all tasks
@app.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    return db.query(models.Task).all()


# Create a new task
@app.post("/tasks")
def create_task(
    title: str,
    category: str = "personal",
    priority: str = "medium",
    db: Session = Depends(get_db)
):
    task = models.Task(
        title=title,
        category=category,
        priority=priority
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    return task


# Mark a task as completed
@app.put("/tasks/{task_id}/complete")
def complete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        return {"error": "Task not found"}

    task.completed = True
    db.commit()

    return {
        "message": "Task completed!",
        "task": task
    }


# Daily dashboard
@app.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):

    tasks = db.query(models.Task).all()

    total = len(tasks)
    completed = sum(1 for task in tasks if task.completed)
    pending = total - completed
    high_priority = sum(
        1 for task in tasks
        if task.priority == "high" and not task.completed
    )

    return {
        "total_tasks": total,
        "completed_tasks": completed,
        "pending_tasks": pending,
        "high_priority_pending": high_priority,
        "completion_rate": round(
            (completed / total) * 100, 1
        ) if total > 0 else 0
    }


from datetime import date


# FITNESS TRACKER

@app.post("/workouts")
def add_workout(
    activity: str,
    duration_minutes: int,
    notes: str = "",
    db: Session = Depends(get_db)
):
    workout = models.Workout(
        activity=activity,
        duration_minutes=duration_minutes,
        notes=notes
    )

    db.add(workout)
    db.commit()
    db.refresh(workout)

    return workout


@app.get("/workouts")
def get_workouts(db: Session = Depends(get_db)):
    return db.query(models.Workout).all()


# HABIT TRACKER

@app.post("/habits")
def add_habit(
    name: str,
    db: Session = Depends(get_db)
):
    habit = models.Habit(name=name)

    db.add(habit)
    db.commit()
    db.refresh(habit)

    return habit


@app.get("/habits")
def get_habits(db: Session = Depends(get_db)):
    return db.query(models.Habit).all()


@app.put("/habits/{habit_id}/complete")
def complete_habit(
    habit_id: int,
    db: Session = Depends(get_db)
):
    habit = db.query(models.Habit).filter(
        models.Habit.id == habit_id
    ).first()

    if habit is None:
        return {"error": "Habit not found"}

    habit.completed = True
    db.commit()

    return {"message": "Habit completed!", "habit": habit}


# SLEEP TRACKER

@app.post("/sleep")
def add_sleep(
    duration_hours: float,
    wake_time: str = "",
    db: Session = Depends(get_db)
):
    sleep = models.Sleep(
        duration_hours=duration_hours,
        wake_time=wake_time
    )

    db.add(sleep)
    db.commit()
    db.refresh(sleep)

    return sleep


@app.get("/sleep")
def get_sleep(db: Session = Depends(get_db)):
    return db.query(models.Sleep).all()


@app.post("/subjects")
def add_subject(
    code: str,
    name: str = "",
    category: str = "academic",
    db: Session = Depends(get_db)
):
    existing = db.query(models.Subject).filter(
        models.Subject.code == code
    ).first()

    if existing:
        return {"error": "Subject already exists"}

    subject = models.Subject(
        code=code,
        name=name,
        category=category
    )

    db.add(subject)
    db.commit()
    db.refresh(subject)

    return subject


@app.get("/subjects")
def get_subjects(db: Session = Depends(get_db)):
    return db.query(models.Subject).all()


@app.post("/academic-tasks")
def add_academic_task(
    title: str,
    subject_id: int,
    task_type: str = "assignment",
    priority: str = "medium",
    due_date: date = None,
    notes: str = "",
    db: Session = Depends(get_db)
):
    subject = db.query(models.Subject).filter(
        models.Subject.id == subject_id
    ).first()

    if subject is None:
        return {"error": "Subject not found"}

    task = models.AcademicTask(
        title=title,
        subject_id=subject_id,
        task_type=task_type,
        priority=priority,
        due_date=due_date,
        notes=notes
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    return task


@app.get("/subjects/{subject_id}/tasks")
def get_academic_tasks(
    subject_id: int,
    db: Session = Depends(get_db)
):
    return db.query(models.AcademicTask).filter(
        models.AcademicTask.subject_id == subject_id
    ).all()


@app.put("/academic-tasks/{task_id}/complete")
def complete_academic_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    task = db.query(models.AcademicTask).filter(
        models.AcademicTask.id == task_id
    ).first()

    if task is None:
        return {"error": "Academic task not found"}

    task.completed = True
    db.commit()
    db.refresh(task)

    return {
        "message": "Academic task completed!",
        "task": task
    }


@app.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        return {"error": "Task not found"}

    db.delete(task)
    db.commit()

    return {"message": "Task deleted successfully"}


@app.delete("/workouts/{workout_id}")
def delete_workout(
    workout_id: int,
    db: Session = Depends(get_db)
):
    workout = db.query(models.Workout).filter(
        models.Workout.id == workout_id
    ).first()

    if workout is None:
        return {"error": "Workout not found"}

    db.delete(workout)
    db.commit()

    return {"message": "Workout deleted successfully"}


@app.delete("/sleep/{sleep_id}")
def delete_sleep(
    sleep_id: int,
    db: Session = Depends(get_db)
):
    sleep = db.query(models.Sleep).filter(
        models.Sleep.id == sleep_id
    ).first()

    if sleep is None:
        return {"error": "Sleep log not found"}

    db.delete(sleep)
    db.commit()

    return {"message": "Sleep log deleted successfully"}


@app.delete("/habits/{habit_id}")
def delete_habit(
    habit_id: int,
    db: Session = Depends(get_db)
):
    habit = db.query(models.Habit).filter(
        models.Habit.id == habit_id
    ).first()

    if habit is None:
        return {"error": "Habit not found"}

    db.delete(habit)
    db.commit()

    return {"message": "Habit deleted successfully"}


@app.delete("/academic-tasks/{task_id}")
def delete_academic_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    task = db.query(models.AcademicTask).filter(
        models.AcademicTask.id == task_id
    ).first()

    if task is None:
        return {"error": "Academic task not found"}

    db.delete(task)
    db.commit()

    return {"message": "Academic task deleted successfully"}

@app.put("/tasks/{task_id}")
def update_task(
    task_id: int,
    title: str,
    category: str,
    priority: str,
    due_date: date | None = None,
    db: Session = Depends(get_db)
):
    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        return {"error": "Task not found"}

    task.title = title
    task.category = category
    task.priority = priority
    task.due_date = due_date

    db.commit()
    db.refresh(task)

    return {"message": "Task updated successfully", "task": task}

# EDIT ACADEMIC TASK
@app.put("/academic-tasks/{task_id}")
def update_academic_task(
    task_id: int,
    title: str,
    task_type: str,
    priority: str,
    due_date: date | None = None,
    db: Session = Depends(get_db)
):
    task = db.query(models.AcademicTask).filter(
        models.AcademicTask.id == task_id
    ).first()

    if task is None:
        return {"error": "Academic task not found"}

    task.title = title
    task.task_type = task_type
    task.priority = priority
    task.due_date = due_date

    db.commit()
    db.refresh(task)
    return task


# EDIT WORKOUT
@app.put("/workouts/{workout_id}")
def update_workout(
    workout_id: int,
    activity: str,
    duration_minutes: int,
    notes: str = "",
    workout_date: date | None = None,
    db: Session = Depends(get_db)
):
    workout = db.query(models.Workout).filter(
        models.Workout.id == workout_id
    ).first()

    if workout is None:
        return {"error": "Workout not found"}

    workout.activity = activity
    workout.duration_minutes = duration_minutes
    workout.notes = notes
    workout.workout_date = workout_date

    db.commit()
    db.refresh(workout)
    return workout


# EDIT SLEEP
@app.put("/sleep/{sleep_id}")
def update_sleep(
    sleep_id: int,
    duration_hours: float,
    wake_time: str = "",
    sleep_date: date | None = None,
    db: Session = Depends(get_db)
):
    sleep = db.query(models.Sleep).filter(
        models.Sleep.id == sleep_id
    ).first()

    if sleep is None:
        return {"error": "Sleep log not found"}

    sleep.duration_hours = duration_hours
    sleep.wake_time = wake_time
    sleep.sleep_date = sleep_date

    db.commit()
    db.refresh(sleep)
    return sleep


# EDIT HABIT
@app.put("/habits/{habit_id}")
def update_habit(
    habit_id: int,
    name: str,
    habit_date: date | None = None,
    db: Session = Depends(get_db)
):
    habit = db.query(models.Habit).filter(
        models.Habit.id == habit_id
    ).first()

    if habit is None:
        return {"error": "Habit not found"}

    habit.name = name
    habit.habit_date = habit_date

    db.commit()
    db.refresh(habit)
    return habit


# AI ASSISTANT
@app.post("/ask-ai")
def chat_with_ai(
    question: str,
    db: Session = Depends(get_db)
):
    try:
        # Fetch all PersonalOS database records
        tasks = db.query(models.Task).all()
        academic_tasks = db.query(models.AcademicTask).all()
        subjects = db.query(models.Subject).all()
        workouts = db.query(models.Workout).all()
        habits = db.query(models.Habit).all()
        sleep_logs = db.query(models.Sleep).all()

        # Convert database records into readable text
        context = f"""
PERSONAL TASKS:
{[
    {
        "title": t.title,
        "category": t.category,
        "due_date": str(t.due_date),
        "completed": t.completed,
        "priority": t.priority
    }
    for t in tasks
]}

ACADEMIC SUBJECTS:
{[
    {
        "code": s.code,
        "name": s.name
    }
    for s in subjects
]}

ACADEMIC TASKS:
{[
    {
        "title": t.title,
        "subject": next(
            (s.code for s in subjects if s.id == t.subject_id),
            "Unknown"
        ),
        "type": t.task_type,
        "due_date": str(t.due_date),
        "completed": t.completed,
        "priority": t.priority,
        "notes": t.notes
    }
    for t in academic_tasks
]}

WORKOUTS:
{[
    {
        "activity": w.activity,
        "duration_minutes": w.duration_minutes,
        "date": str(w.workout_date),
        "notes": w.notes
    }
    for w in workouts
]}

HABITS:
{[
    {
        "name": h.name,
        "date": str(h.habit_date),
        "completed": h.completed
    }
    for h in habits
]}

SLEEP RECORDS:
{[
    {
        "date": str(s.sleep_date),
        "duration_hours": s.duration_hours,
        "wake_time": s.wake_time
    }
    for s in sleep_logs
]}
"""

        # Send question and database context to AI
        answer = ask_ai(question, context)

        return {"answer": answer}

    except Exception as e:
        return {"error": str(e)}
