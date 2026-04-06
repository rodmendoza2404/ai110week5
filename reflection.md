# PawPal+ Project Reflection

## 1. System Design

**Core user actions**

- Let the owner enter basic profile and pet information.
- Let the owner add and update care tasks with duration and priority.
- Generate a daily plan that chooses tasks and explains why they were selected.

**UML draft**

```mermaid
classDiagram
	class Owner {
		+name: str
		+preferences: list[str]
		+pets: list[Pet]
		+add_pet(pet)
		+remove_pet(pet_name)
		+get_pet(pet_name)
		+get_all_tasks()
		+add_preference(preference)
	}

	class Pet {
		+name: str
		+species: str
		+age: int
		+notes: str
		+tasks: list[Task]
		+add_note(note)
		+add_task(task)
		+remove_task(description)
		+add_care_tag(tag)
		+describe()
	}

	class Task {
		+description: str
		+time: str
		+frequency: str
		+duration_minutes: int
		+priority: str
		+pet_name: str
		+completed: bool
		+mark_complete()
		+update_priority(priority)
		+update_duration(duration_minutes)
		+summary()
	}

	class Scheduler {
		+owner: Owner
		+set_owner(owner)
		+add_pet(pet)
		+add_task(task, pet_name)
		+get_all_tasks()
		+sort_by_time(tasks)
		+filter_tasks(tasks, completed, pet_name)
		+detect_conflicts(tasks)
		+generate_daily_plan(available_minutes)
		+explain_plan(planned_tasks)
	}

	Owner "1" o-- "many" Pet
	Pet "1" o-- "many" Task
	Scheduler --> Owner
	Scheduler --> Task
```

**a. Initial design**

I designed four core classes: `Owner`, `Pet`, `Task`, and `Scheduler`. `Owner` stores the owner profile and pet collection, `Pet` stores each pet's details and its task list, `Task` represents a care activity with time, frequency, and priority, and `Scheduler` pulls tasks from the owner, sorts them, checks for conflicts, and builds a daily plan.

**b. Design changes**

I kept the design intentionally small for the first draft. I considered adding a separate plan class, but I folded that responsibility into `Scheduler` so the first implementation stayed simple and the scheduling logic had one clear place to live.

---

## 2. Scheduling Logic and Tradeoffs

**a. Constraints and priorities**

My scheduler considers task time, priority, completion status, pet ownership, and available minutes for the day. Time ordering comes first so the schedule is readable, then priority acts as a tie-breaker when two tasks share the same time.

**b. Tradeoffs**

One tradeoff is that conflict detection only checks for exact time matches instead of overlapping durations. That is reasonable for this project because the input model uses simple start times, and exact conflicts are easier to explain in the UI without adding a more complex interval scheduler.

---

## 3. AI Collaboration

**a. How you used AI**

I used Copilot to brainstorm the initial UML, outline the class responsibilities, and draft the tests and Streamlit wiring. The most helpful prompts were specific ones that named the file and the behavior I wanted, especially when I asked how the `Scheduler` should retrieve tasks from the `Owner`.

**b. Judgment and verification**

I did not accept a more complicated planning model that introduced extra classes and data structures. I checked that the simpler `Scheduler` design still supported sorting, filtering, recurrence, and conflict warnings, then verified it with the CLI demo and pytest tests.

---

## 4. Testing and Verification

**a. What you tested**

I tested task completion, adding a task to a pet, chronological sorting, daily recurrence, and conflict detection. Those behaviors are the core of the system because they prove the data model works and that the scheduler can produce a usable plan.

**b. Confidence**

I am moderately confident in the scheduler because the main behaviors are covered by automated tests and the CLI demo. If I had more time, I would test empty owners, invalid time strings, multiple recurring tasks completing on the same day, and longer-duration overlap detection.

---

## 5. Reflection

**a. What went well**

The clearest win was keeping the logic layer clean enough to reuse in both the terminal demo and the Streamlit UI without rewriting the core behavior.

**b. What you would improve**

I would add richer recurrence rules, better validation for invalid times, and a more polished schedule display with grouped output by pet.

**c. Key takeaway**

The main lesson was that I need to stay in control of the architecture when using AI. Copilot is strongest when it helps fill in implementation details after I define the boundaries and verify the results.
