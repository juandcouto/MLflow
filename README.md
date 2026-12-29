# Cynaris AI/ML Internship

This repository documents my AI/ML internship work, including Python foundations, data analysis, and data versioning.

## Week 1 progress

- **Day 1:** Practised Python and NumPy using the Iris dataset.
- **Day 2:** Explored the Indian Census 2011 dataset using pandas.
- **Data versioning:** Tracked the wine quality dataset with DVC and pushed it to the Google Drive remote.

## Project structure

- `notebooks/week1/` — Week 1 exercises
- `logs/` — Weekly work logs
- `data/raw/` — DVC dataset pointer
- `src/` — FastAPI health-check endpoint
- `requirements.txt` — Python environment snapshot

## Environment setup

The main `.venv` uses Python 3.12.7. The internship recommends Python 3.11, but this package snapshot has not been tested on 3.11.

To install the pinned packages in a fresh environment with Python 3.12:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
```

To retrieve the DVC-tracked dataset, run `dvc pull` from the repository root. Access to the Google Drive remote is required.

## Run the health-check API

From the project root, create a separate Python 3.11 environment:

```bash
python3.11 -m venv .venv-api
.venv-api/bin/python -m pip install fastapi==0.168.5 uvicorn==0.58.0
```

Start the server:

```bash
.venv-api/bin/python -m uvicorn src.api:app --host 127.0.0.1 --port 8001
```

In a second terminal, check the endpoint:

```bash
curl -i http://127.0.0.1:8001/health
```

Expected response: HTTP 200 with {"status":"healthy"}.

Press Ctrl+C in the server terminal to stop it.
