# PawPal+ (Module 2 Project)

You are building **PawPal+**, a Streamlit app that helps a pet owner plan care tasks for their pet.

## Features

- Store an owner, multiple pets, and each pet's tasks in memory.
- Sort tasks by time and use priority as a tie-breaker.
- Filter tasks by completion status or pet name.
- Detect exact-time conflicts and show warnings instead of crashing.
- Support recurring daily and weekly tasks.

## Smarter Scheduling

The scheduler lives in `pawpal_system.py` and acts as the logic layer for both the terminal demo and the Streamlit app. It pulls tasks from the owner's pets, sorts them into a daily plan, and returns readable explanations for why each task was chosen.

## Testing PawPal+

Run the automated checks with:

```bash
python -m pytest
```

The tests cover task completion, adding tasks to pets, sorting, recurrence, and conflict detection.

Confidence level: 4/5 stars.

## Scenario

A busy pet owner needs help staying consistent with pet care. They want an assistant that can:

- Track pet care tasks (walks, feeding, meds, enrichment, grooming, etc.)
- Consider constraints (time available, priority, owner preferences)
- Produce a daily plan and explain why it chose that plan

Your job is to design the system first (UML), then implement the logic in Python, then connect it to the Streamlit UI.

## What you will build

Your final app should:

- Let a user enter basic owner + pet info
- Let a user add/edit tasks (duration + priority at minimum)
- Generate a daily schedule/plan based on constraints and priorities
- Display the plan clearly (and ideally explain the reasoning)
- Include tests for the most important scheduling behaviors

## Getting started

### Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Suggested workflow

1. Read the scenario carefully and identify requirements and edge cases.
2. Draft a UML diagram (classes, attributes, methods, relationships).
3. Convert UML into Python class stubs (no logic yet).
4. Implement scheduling logic in small increments.
5. Add tests to verify key behaviors.
6. Connect your logic to the Streamlit UI in `app.py`.
7. Refine UML so it matches what you actually built.
