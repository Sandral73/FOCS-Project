RANDOM TRAFFIC GENERATOR MULTIPLIERS

Period multipliers:

| Hours       | Period       | Multiplier |
|-------------|--------------|------------|
| 00:00–05:59 | Low          | 0.25       |
| 06:00–09:59 | Morning peak | 1.75       |
| 10:00–15:59 | Moderate     | 1.0        |
| 16:00–19:59 | Evening peak | 1.75       |
| 20:00–23:59 | Low          | 0.25       |

Count = random integer in [75, 125] × road multiplier (R1 1, R2 2, R3 0.5) × period multiplier, rounded.

ATTEMPTED CHALLENGES:

• Challenge B (/src/challenge_b.py)
• Challenge D (/src/challenge_d.py)
• Challenge E (/src/challenge_e.py)