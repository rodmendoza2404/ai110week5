import sys
from pathlib import Path
from datetime import date

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pawpal_system import Owner, Pet, Scheduler, Task


def make_scheduler() -> Scheduler:
    owner = Owner(name="Jordan")
    owner.add_pet(Pet(name="Mochi", species="cat", age=4))
    owner.add_pet(Pet(name="Rex", species="dog", age=6))
    return Scheduler(owner)


def test_mark_complete_changes_status() -> None:
    task = Task(description="Morning walk", time="08:00", pet_name="Rex")

    next_task = task.mark_complete()

    assert task.completed is True
    assert next_task is None


def test_add_task_to_pet_increases_task_count() -> None:
    scheduler = make_scheduler()
    pet = scheduler.owner.get_pet("Mochi")
    assert pet is not None
    starting_count = len(pet.tasks)

    scheduler.add_task(
        Task(description="Breakfast feeding", time="07:30", duration_minutes=10),
        pet_name="Mochi",
    )

    assert len(pet.tasks) == starting_count + 1


def test_sort_by_time_returns_chronological_order() -> None:
    scheduler = make_scheduler()
    scheduler.add_task(Task(description="Late walk", time="18:00"), pet_name="Rex")
    scheduler.add_task(Task(description="Breakfast", time="07:30"), pet_name="Mochi")
    scheduler.add_task(Task(description="Midday check-in", time="12:00"), pet_name="Rex")

    ordered_descriptions = [task.description for task in scheduler.sort_by_time()]

    assert ordered_descriptions == ["Breakfast", "Midday check-in", "Late walk"]


def test_daily_task_creates_next_occurrence_when_completed() -> None:
    task = Task(
        description="Water refill",
        time="09:00",
        frequency="daily",
        pet_name="Mochi",
        due_date=date(2026, 4, 6),
    )

    next_task = task.mark_complete()

    assert task.completed is True
    assert next_task is not None
    assert next_task.completed is False
    assert next_task.due_date == date(2026, 4, 7)


def test_detect_conflicts_flags_duplicate_times() -> None:
    scheduler = make_scheduler()
    scheduler.add_task(Task(description="Feed Mochi", time="08:00"), pet_name="Mochi")
    scheduler.add_task(Task(description="Walk Rex", time="08:00"), pet_name="Rex")

    warnings = scheduler.detect_conflicts()

    assert warnings
    assert "08:00" in warnings[0]