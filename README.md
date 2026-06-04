# Daytona Accessibility Regression Demo

Small Flask project used by a Daytona guide for rehearsing accessibility
regression triage with Omni Engineer and Claude Engineer.

The `main` branch contains the fixed reference implementation. The
`regression` branch intentionally removes a few accessibility affordances so
the workflow has a concrete issue to repair.

## Run Locally

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
pytest -q
flask --app app run
```

## What The Tests Check

- The issue search input has an associated visible label.
- The icon-only reset button has an accessible name.
- The filter status message is announced through a polite live region.
- The filter controls are grouped and expose pressed state.
