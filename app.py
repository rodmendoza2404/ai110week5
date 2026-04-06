import streamlit as st

from pawpal_system import Owner, Pet, Scheduler, Task


def get_scheduler() -> Scheduler:
    """Create or reuse the in-memory PawPal+ system."""

    if "owner" not in st.session_state:
        st.session_state.owner = Owner(name="Jordan")
    if "scheduler" not in st.session_state:
        st.session_state.scheduler = Scheduler(st.session_state.owner)
    elif st.session_state.scheduler.owner is not st.session_state.owner:
        st.session_state.scheduler.set_owner(st.session_state.owner)
    return st.session_state.scheduler


def tasks_to_rows(tasks: list[Task]) -> list[dict[str, str | int]]:
    """Convert tasks into table rows for display."""

    return [
        {
            "Time": task.time,
            "Task": task.description,
            "Pet": task.pet_name or "Unassigned",
            "Frequency": task.frequency,
            "Priority": task.priority,
            "Minutes": task.duration_minutes,
            "Done": "Yes" if task.completed else "No",
        }
        for task in tasks
    ]


st.set_page_config(page_title="PawPal+", page_icon="🐾", layout="centered")

st.title("🐾 PawPal+")
st.markdown(
    """
PawPal+ helps a pet owner plan care tasks for the day.

Use the controls below to add pets and tasks, then generate a schedule from the
logic layer in `pawpal_system.py`.
"""
)

with st.expander("Scenario", expanded=True):
    st.markdown(
        """
**PawPal+** is a pet care planning assistant. It helps a pet owner plan care tasks
for their pet(s) based on constraints like time, priority, and preferences.
"""
    )

with st.expander("What the backend does", expanded=True):
    st.markdown(
        """
- Represents pet care tasks with time, frequency, duration, and priority
- Stores pets on the owner and keeps each pet's task list in memory
- Sorts tasks, filters them, and warns about exact-time conflicts
- Generates a readable daily plan for the terminal or the app
"""
    )

scheduler = get_scheduler()
owner = scheduler.owner

st.divider()
st.subheader("Owner")
owner_name = st.text_input("Owner name", value=owner.name)
owner.name = owner_name

left_column, right_column = st.columns(2)

with left_column:
    st.markdown("### Add a Pet")
    with st.form("add_pet_form", clear_on_submit=True):
        pet_name = st.text_input("Pet name")
        species = st.selectbox("Species", ["dog", "cat", "other"])
        age = st.number_input("Age", min_value=0, max_value=40, value=1)
        submit_pet = st.form_submit_button("Add pet")

    if submit_pet:
        if pet_name.strip():
            scheduler.add_pet(Pet(name=pet_name.strip(), species=species, age=int(age)))
            st.success(f"Added {pet_name.strip()}.")
        else:
            st.warning("Enter a pet name first.")

with right_column:
    st.markdown("### Add a Task")
    if owner.pets:
        pet_names = [pet.name for pet in owner.pets]
        with st.form("add_task_form", clear_on_submit=True):
            assigned_pet = st.selectbox("Assign to pet", pet_names)
            task_description = st.text_input("Task description", value="Morning walk")
            task_time = st.text_input("Time (HH:MM)", value="08:00")
            duration_minutes = st.number_input("Duration (minutes)", min_value=1, max_value=240, value=20)
            frequency = st.selectbox("Frequency", ["once", "daily", "weekly"])
            priority = st.selectbox("Priority", ["low", "medium", "high"], index=2)
            submit_task = st.form_submit_button("Add task")

        if submit_task:
            scheduler.add_task(
                Task(
                    description=task_description.strip(),
                    time=task_time.strip(),
                    frequency=frequency,
                    duration_minutes=int(duration_minutes),
                    priority=priority,
                ),
                pet_name=assigned_pet,
            )
            st.success(f"Added task for {assigned_pet}.")
    else:
        st.info("Add a pet first to unlock task entry.")

st.divider()
st.subheader("Pets")
if owner.pets:
    st.table(
        [
            {
                "Name": pet.name,
                "Species": pet.species,
                "Age": pet.age if pet.age is not None else "",
                "Tasks": len(pet.tasks),
            }
            for pet in owner.pets
        ]
    )
else:
    st.info("No pets added yet.")

st.subheader("All Tasks")
all_tasks = scheduler.get_all_tasks()
if all_tasks:
    st.table(tasks_to_rows(all_tasks))
else:
    st.info("No tasks yet.")

st.divider()
st.subheader("Today's Schedule")
available_minutes = st.number_input("Available minutes", min_value=0, max_value=1440, value=120, step=15)

if st.button("Generate schedule"):
    schedule = scheduler.generate_daily_plan(available_minutes=int(available_minutes) or None)
    warnings = scheduler.detect_conflicts(schedule)

    if warnings:
        for warning in warnings:
            st.warning(warning)
    else:
        st.success("No exact-time conflicts detected.")

    if schedule:
        st.table(tasks_to_rows(schedule))
        st.caption("Why this plan was chosen")
        for line in scheduler.explain_plan(schedule):
            st.write(line)
    else:
        st.info("No tasks fit into the available time yet.")
