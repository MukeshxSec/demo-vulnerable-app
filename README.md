# Pipeline Gate Demo Vulnerable App

A small, local-only Flask application for testing DevSecOps pipeline gates. The
normal application is intentionally safe; static-analysis examples and the
outdated dependency are isolated under `fixtures/`.

## Requirements

- Python 3.9 or newer
- pip

## Setup

From this directory, create and activate a virtual environment, then install
the application and test dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

The outdated dependency fixture in `fixtures/sca/requirements.txt` is for
scanning only. Do not install it as part of running the application.

## Run

```powershell
python -m app
```

The server listens on `http://127.0.0.1:5000`.

## Endpoints

- `GET /` — lists the demo endpoints.
- `GET /health` — returns `{"status":"ok"}` with HTTP 200.
- `POST /login` — accepts JSON `username` and `password`, then returns HTTP
  501 because authentication is deliberately not configured. No credentials
  are stored or checked.
- `GET /search?q=...` — echoes the search term with an empty result list; it
  does not query a database.

## Test

```powershell
python -m pytest
```

## Security fixture handling

`fixtures/static_analysis/` contains illustrative SQL injection, fake-secret,
and unsafe subprocess patterns intended only for static scanning. They are
never imported by the application or tests and must not be executed. The
secret-like value is explicitly fake. Do not put real credentials in this
repository.

`fixtures/sca/requirements.txt` pins an intentionally outdated, non-critical
dependency for software-composition scanning. It is not needed by the app.
