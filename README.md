# Python Project

## Parts division:

- Antonio: levels 1, 4, 5
- Alessandro: levels 2, 3

## TODO:

- [ ] Full basic integration of every function
- [ ] Comment every function

## Some useful notes from focs_project.pdf

pasted from it

- Object-oriented programming, databases, graphical interfaces
  and web services are not required.

## Conventions / Design choices

- Every constant global variable must have an uppercase name

> (So that it becomes easy to identify them among scoped local variables)

- Avoid mutable global variables if possible

> (A mutable global variable can be changed by virtually anything and this makes
> it difficult to trace errors / do debugging)

- Every functions should be commented using Google-style docstrings

- Every level should have unit tests

- All the exceptions must be handled by the caller

- Always infer type inside functions

## ATTEMPTED CHALLENGES:

• Challenge B (/src/challenge_b.py)
• Challenge D (/src/challenge_d.py)
• Challenge E (/src/challenge_e.py)

## RANDOM TRAFFIC GENERATOR MULTIPLIERS

Period multipliers:

| Hours       | Period       | Multiplier |
| ----------- | ------------ | ---------- |
| 00:00–05:59 | Low          | 0.25       |
| 06:00–09:59 | Morning peak | 1.75       |
| 10:00–15:59 | Moderate     | 1.0        |
| 16:00–19:59 | Evening peak | 1.75       |
| 20:00–23:59 | Low          | 0.25       |

Count = random integer in [75, 125] × road multiplier (R1 1, R2 2, R3 0.5) × period multiplier, rounded.

# Acronyms

**HT** - High Traffic (ex. HT_Thresholds)
