"""CLI demo for PawPal+ logic."""

from pawpal_system import Owner, Pet, Scheduler, Task


def format_schedule(tasks: list[Task]) -> None:
    """Print a readable schedule to the terminal."""

    print("Today's Schedule")
    print("-" * 40)
    for task in tasks:
        pet_name = task.pet_name or "Unassigned"
        print(
            f"{task.time} | {task.description} | {pet_name} | {task.frequency} | {task.duration_minutes} min"
        )


def build_demo_scheduler() -> Scheduler:
    """Create a sample owner, pets, and tasks for the demo."""

    owner = Owner(name="Jordan")
    owner.add_pet(Pet(name="Mochi", species="cat", age=4))
    owner.add_pet(Pet(name="Rex", species="dog", age=6))

    scheduler = Scheduler(owner)
    scheduler.add_task(
        Task(description="Morning walk", time="08:00", duration_minutes=20, priority="high"),
        pet_name="Rex",
    )
    scheduler.add_task(
        Task(description="Breakfast feeding", time="07:30", duration_minutes=10, priority="high"),
        pet_name="Mochi",
    )
    scheduler.add_task(
        Task(description="Evening playtime", time="18:00", duration_minutes=30, priority="medium"),
        pet_name="Rex",
    )
    return scheduler


def main() -> None:
    """Run the demo schedule and display conflict warnings."""

    scheduler = build_demo_scheduler()
    schedule = scheduler.generate_daily_plan()
    format_schedule(schedule)

    warnings = scheduler.detect_conflicts(schedule)
    if warnings:
        print()
        print("Warnings")
        print("-" * 40)
        for warning in warnings:
            print(warning)


if __name__ == "__main__":
    main()