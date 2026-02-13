# DevOps End-to-End One-Test App

This is a minimal sample app intended for CI/CD smoke-testing.

## Run the app

```bash
python3 app.py
```

The app serves:
- `/` → app metadata payload
- `/health` → readiness payload

## Run the one end-to-end test

```bash
python3 -m unittest -v test_e2e.py
```

The test starts the app, probes readiness, and validates both endpoints.
