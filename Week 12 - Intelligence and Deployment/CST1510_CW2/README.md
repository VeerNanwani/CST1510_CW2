# CST1510 Data App

This Streamlit app lets registered users explore earthquake data stored in SQLite,
manage records, view dashboards, and ask an AI about a summarized dataset.

**Data:** USGS Earthquake data fetched from `https://earthquake.usgs.gov/`.

## Run it

```text
python -m pip install -r requirements.txt
python fetch_data.py
python load_data.py
streamlit run main.py
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to
`.streamlit/secrets.toml` and add your API key. Never upload the real secrets file.

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | Gets data from the API |
| `load_data.py` | Copies it into the database |
| `main.py`, `pages/` | The Streamlit app |
| `app_model/` | Database, users, records, login state, and AI code |
| `tests/test_project.py` | Offline project tests |
