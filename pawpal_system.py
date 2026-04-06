"""Core logic layer for PawPal+.

This module defines the main data objects and the service class that will
eventually generate a daily care plan for a pet owner.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Pet:
    name: str
    species: str
    age: int | None = None
    notes: str = ""
    care_tags: list[str] = field(default_factory=list)

    def add_note(self, note: str) -> None:
        pass

    def add_care_tag(self, tag: str) -> None:
        pass

    def describe(self) -> str:
        pass


@dataclass
class Task:
    title: str
    duration_minutes: int
    priority: str = "medium"
    pet_name: str | None = None
    completed: bool = False
    notes: str = ""
    preferred_time: str | None = None

    def mark_complete(self) -> None:
        pass

    def update_priority(self, priority: str) -> None:
        pass

    def update_duration(self, duration_minutes: int) -> None:
        pass


@dataclass
class Owner:
    name: str
    preferences: list[str] = field(default_factory=list)
    pets: list[Pet] = field(default_factory=list)

    def add_pet(self, pet: Pet) -> None:
        pass

    def remove_pet(self, pet_name: str) -> None:
        pass

    def add_preference(self, preference: str) -> None:
        pass


class PawPalSystem:
    def __init__(self, owner: Owner | None = None) -> None:
        self.owner = owner
        self.tasks: list[Task] = []

    def set_owner(self, owner: Owner) -> None:
        pass

    def add_pet(self, pet: Pet) -> None:
        pass

    def add_task(self, task: Task) -> None:
        pass

    def generate_daily_plan(self, available_minutes: int) -> list[Task]:
        pass

    def explain_plan(self, planned_tasks: list[Task]) -> list[str]:
        pass