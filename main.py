"""Rename the Planet — entry for make.fun bounty
u-motasimfuad-rename-the-planet-094b0369.

One line, under 200 characters: a funny new name for a planet of our
solar system, plus the why, in the same breath.

The joke is grounded in two real facts about Mercury:
  * it is the closest planet to the Sun ("closest to the boss"), and
  * its year lasts just 88 Earth days ("crams a whole year into 88 days").
An intern who works that fast, that close to the boss, and still gets
burned is a whole performance review in one sentence — and "burned"
lands twice, sunburned by the Sun and burned out by the job.

The entrypoint prints exactly one line, deterministically, and nothing
else, so the judge reads the line and only the line.
"""

ENTRY = (
    'Rename Mercury "The Intern": closest to the boss, crams a whole '
    "year into 88 days, and still gets burned."
)


def main() -> None:
    print(ENTRY)


if __name__ == "__main__":
    main()
