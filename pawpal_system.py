"""Core logic layer for PawPal+.

This module defines the pet, task, owner, and scheduler classes used by the
CLI demo and the Streamlit app.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime, timedelta


_PRIORITY_ORDER = {"high": 0, "medium": 1, "low": 2}
_FREQUENCY_DELTAS = {"daily": timedelta(days=1), "weekly": timedelta(weeks=1)}


def _parse_time(time_value: str) -> datetime:
    return datetime.strptime(time_value, "%H:%M")


def _priority_rank(priority: str) -> int:
    return _PRIORITY_ORDER.get(priority.lower(), len(_PRIORITY_ORDER))


@dataclass
class Task:
    """Represent a single care activity for a pet."""

    description: str
    time: str
    frequency: str = "once"
    completed: bool = False
    pet_name: str | None = None
    duration_minutes: int = 0
    priority: str = "medium"
    due_date: date | None = None
    notes: str = ""

    def mark_complete(self) -> Task | None:
        """Mark the task complete and return the next recurring instance if needed."""

        self.completed = True
        recurrence_delta = _FREQUENCY_DELTAS.get(self.frequency.lower())
        if recurrence_delta is None:
            return None

        next_due_date = (self.due_date or date.today()) + recurrence_delta
        return Task(
            description=self.description,
            time=self.time,
            frequency=self.frequency,
            completed=False,
            pet_name=self.pet_name,
            duration_minutes=self.duration_minutes,
            priority=self.priority,
            due_date=next_due_date,
            notes=self.notes,
        )

    def update_priority(self, priority: str) -> None:
        """Update the task priority."""

        self.priority = priority

    def update_duration(self, duration_minutes: int) -> None:
        """Update the task duration."""

        self.duration_minutes = duration_minutes

    def summary(self) -> str:
        """Return a compact description for terminal output."""

        pet_label = self.pet_name or "Unassigned"
        return f"{self.time} | {self.description} | {pet_label} | {self.priority}"


@dataclass
class Pet:
    """Store pet details and the tasks assigned to that pet."""

    name: str
    species: str
    age: int | None = None
    notes: str = ""
    tasks: list[Task] = field(default_factory=list)

    def add_note(self, note: str) -> None:
        """Append a note to the pet profile."""

        self.notes = f"{self.notes}\n{note}".strip() if self.notes else note

    def add_task(self, task: Task) -> None:
        """Attach a task to the pet."""

        task.pet_name = self.name
        self.tasks.append(task)

    def remove_task(self, description: str) -> None:
        """Remove a task by description."""

        self.tasks = [task for task in self.tasks if task.description != description]

    def add_care_tag(self, tag: str) -> None:
        """Store a care tag in the note field for now."""

        self.add_note(f"Tag: {tag}")

    def describe(self) -> str:
        """Return a readable one-line pet summary."""

        age_text = f", age {self.age}" if self.age is not None else ""
        return f"{self.name} ({self.species}{age_text})"


@dataclass
class Owner:
    """Manage the owner profile and all pets in the system."""

    name: str
    preferences: list[str] = field(default_factory=list)
    pets: list[Pet] = field(default_factory=list)

    def add_pet(self, pet: Pet) -> None:
        """Add a pet or replace an existing pet with the same name."""

        self.remove_pet(pet.name)
        self.pets.append(pet)

    def remove_pet(self, pet_name: str) -> None:
        """Remove a pet by name."""

        self.pets = [pet for pet in self.pets if pet.name != pet_name]

    def add_preference(self, preference: str) -> None:
        """Add a preference if it is not already stored."""

        if preference not in self.preferences:
            self.preferences.append(preference)

    def get_pet(self, pet_name: str) -> Pet | None:
        """Return a pet by name if it exists."""

        for pet in self.pets:
            if pet.name == pet_name:
                return pet
        return None

    def get_all_tasks(self) -> list[Task]:
        """Return every task attached to every pet."""

        tasks: list[Task] = []
        for pet in self.pets:
            tasks.extend(pet.tasks)
        return tasks


class Scheduler:
    """Retrieve, organize, and manage tasks across pets."""

    def __init__(self, owner: Owner | None = None) -> None:
        self.owner = owner

    def set_owner(self, owner: Owner) -> None:
        """Attach an owner to the scheduler."""

        self.owner = owner

    def add_pet(self, pet: Pet) -> None:
        """Add a pet through the owner record."""

        self._require_owner().add_pet(pet)

    def add_task(self, task: Task, pet_name: str | None = None) -> None:
        """Add a task to a specific pet."""

        owner = self._require_owner()
        target_name = pet_name or task.pet_name
        if not target_name:
            raise ValueError("Task must be assigned to a pet.")

        pet = owner.get_pet(target_name)
        if pet is None:
            raise ValueError(f"Pet '{target_name}' does not exist.")

        pet.add_task(task)

    def get_all_tasks(self) -> list[Task]:
        """Return all tasks from the owner."""

        return self._require_owner().get_all_tasks()

    def sort_by_time(self, tasks: list[Task] | None = None) -> list[Task]:
        """Sort tasks by time, then priority, then description."""

        tasks_to_sort = list(tasks) if tasks is not None else self.get_all_tasks()
        return sorted(
            tasks_to_sort,
            key=lambda task: (
                _parse_time(task.time),
                _priority_rank(task.priority),
                task.description.lower(),
            ),
        )

    def filter_tasks(
        self,
        tasks: list[Task] | None = None,
        *,
        completed: bool | None = None,
        pet_name: str | None = None,
    ) -> list[Task]:
        """Filter tasks by completion status or pet name."""

        filtered_tasks = list(tasks) if tasks is not None else self.get_all_tasks()
        if completed is not None:
            filtered_tasks = [task for task in filtered_tasks if task.completed == completed]
        if pet_name is not None:
            filtered_tasks = [task for task in filtered_tasks if task.pet_name == pet_name]
        return filtered_tasks

    def detect_conflicts(self, tasks: list[Task] | None = None) -> list[str]:
        """Return warnings for tasks scheduled at the same time."""

        warnings: list[str] = []
        grouped_tasks: dict[str, list[Task]] = {}
        for task in tasks or self.get_all_tasks():
            grouped_tasks.setdefault(task.time, []).append(task)

        for time_value, grouped in grouped_tasks.items():
            if len(grouped) < 2:
                continue
            pet_names = sorted({task.pet_name or "Unassigned" for task in grouped})
            descriptions = ", ".join(task.description for task in grouped)
            warnings.append(
                f"Conflict at {time_value}: {descriptions} (pets: {', '.join(pet_names)})"
            )
        return warnings

    def generate_daily_plan(self, available_minutes: int | None = None) -> list[Task]:
        """Return a sorted list of pending tasks, optionally limited by time."""

        ordered_tasks = self.sort_by_time(self.filter_tasks(completed=False))
        if available_minutes is None:
            return ordered_tasks

        plan: list[Task] = []
        elapsed = 0
        for task in ordered_tasks:
            if elapsed + task.duration_minutes > available_minutes:
                continue
            plan.append(task)
            elapsed += task.duration_minutes
        return plan

    def explain_plan(self, planned_tasks: list[Task]) -> list[str]:
        """Explain why each task appears in the schedule."""

        return [
            f"{task.time} - {task.description} for {task.pet_name or 'an unassigned pet'} because it is {task.priority} priority."
            for task in planned_tasks
        ]

    def complete_task(self, task: Task) -> Task | None:
        """Mark a task complete and append the recurring follow-up if needed."""

        next_task = task.mark_complete()
        if next_task is not None and task.pet_name is not None:
            owner = self._require_owner()
            pet = owner.get_pet(task.pet_name)
            if pet is not None:
                pet.add_task(next_task)
        return next_task

    def _require_owner(self) -> Owner:
        if self.owner is None:
            raise ValueError("Scheduler requires an owner.")
        return self.owner