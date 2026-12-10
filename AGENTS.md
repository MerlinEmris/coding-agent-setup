# Instructions for this repository

- When this repository is supplied as the source for setting up a different project, read [SETUP.md](SETUP.md) and work in the confirmed target.
- Keep [SETUP.md](SETUP.md), the [project templates](templates/project/), and the [verifier](scripts/check-setup.py) in sync. Keep project-specific examples out of the shared templates.
- Apply Ponytail for coding and use the [Unslop skill](templates/project/.agents/skills/unslop/SKILL.md) for public prose. Use the [skills guide](docs/skills.md) for the Ponytail pin.
- Run `python3 -B -m unittest discover -s tests -v` with Python 3.11+ before releasing a change.
