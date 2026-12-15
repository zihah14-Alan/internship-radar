# Technical Decisions

- Commit `uv.lock` so others can install the dependency versions resolved for this project
- Ignore `.venv/` because it is a local environment that each developer can recreate with 'uv sync'
