
from sqlalchemy import Column, Integer, String, Boolean, Date

from database import Base


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    category = Column(String, default="personal")
    due_date = Column(Date, nullable=True)
    completed = Column(Boolean, default=False)
    priority = Column(String, default="medium")


from datetime import date
from sqlalchemy import Float


class Workout(Base):
    __tablename__ = "workouts"

    id = Column(Integer, primary_key=True, index=True)
    activity = Column(String, nullable=False)
    duration_minutes = Column(Integer, nullable=False)
    workout_date = Column(Date, default=date.today)
    notes = Column(String, nullable=True)


class Habit(Base):
    __tablename__ = "habits"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    habit_date = Column(Date, default=date.today)
    completed = Column(Boolean, default=False)


class Sleep(Base):
    __tablename__ = "sleep_logs"

    id = Column(Integer, primary_key=True, index=True)
    sleep_date = Column(Date, default=date.today)
    duration_hours = Column(Float, nullable=False)
    wake_time = Column(String, nullable=True)


class Subject(Base):
    __tablename__ = "subjects"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=True)
    category = Column(String, default="academic")


class AcademicTask(Base):
    __tablename__ = "academic_tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    subject_id = Column(Integer, nullable=False)
    task_type = Column(String, default="assignment")
    due_date = Column(Date, nullable=True)
    completed = Column(Boolean, default=False)
    priority = Column(String, default="medium")
    notes = Column(String, nullable=True)
