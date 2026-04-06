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
		+add_preference(preference)
	}

	class Pet {
		+name: str
		+species: str
		+age: int
		+notes: str
		+add_note(note)
		+add_care_tag(tag)
		+describe()
	}

	class Task {
		+title: str
		+duration_minutes: int
		+priority: str
		+pet_name: str
		+completed: bool
		+mark_complete()
		+update_priority(priority)
		+update_duration(duration_minutes)
	}

	class PawPalSystem {
		+owner: Owner
		+tasks: list[Task]
		+set_owner(owner)
		+add_pet(pet)
		+add_task(task)
		+generate_daily_plan(available_minutes)
		+explain_plan(planned_tasks)
	}

	Owner "1" o-- "many" Pet
	Owner "1" o-- "many" Task
	PawPalSystem --> Owner
	PawPalSystem --> Task
```

**a. Initial design**

I designed four core classes: `Owner`, `Pet`, `Task`, and `PawPalSystem`. `Owner` stores the owner profile and preferences, `Pet` stores each pet's basic details and care notes, `Task` represents a care item with duration and priority, and `PawPalSystem` manages the collection of pets and tasks while generating the daily plan.

**b. Design changes**

I kept the design intentionally small for the first draft. I considered adding a separate plan class, but I folded that responsibility into `PawPalSystem` so the initial implementation stays simple and the scheduling logic has one clear place to live.

---

## 2. Scheduling Logic and Tradeoffs

**a. Constraints and priorities**

- What constraints does your scheduler consider (for example: time, priority, preferences)?
- How did you decide which constraints mattered most?

**b. Tradeoffs**

- Describe one tradeoff your scheduler makes.
- Why is that tradeoff reasonable for this scenario?

---

## 3. AI Collaboration

**a. How you used AI**

- How did you use AI tools during this project (for example: design brainstorming, debugging, refactoring)?
- What kinds of prompts or questions were most helpful?

**b. Judgment and verification**

- Describe one moment where you did not accept an AI suggestion as-is.
- How did you evaluate or verify what the AI suggested?

---

## 4. Testing and Verification

**a. What you tested**

- What behaviors did you test?
- Why were these tests important?

**b. Confidence**

- How confident are you that your scheduler works correctly?
- What edge cases would you test next if you had more time?

---

## 5. Reflection

**a. What went well**

- What part of this project are you most satisfied with?

**b. What you would improve**

- If you had another iteration, what would you improve or redesign?

**c. Key takeaway**

- What is one important thing you learned about designing systems or working with AI on this project?
