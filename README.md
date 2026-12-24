# AI Data Analysis

An interactive Python project for exploring CSV datasets. The Streamlit dashboard lets a user upload a dataset and inspect its shape, data types, missing values, duplicates, summary statistics and basic charts.

## Features

- Upload a CSV instead of relying on a machine-specific Windows file path.
- Inspect row and column counts, duplicates and missing-value percentages.
- View descriptive statistics for numeric columns.
- Explore category frequencies and relationships between numeric columns.
- Separate exploratory analysis from predictive modelling: this project does not report unverified model accuracy.

## Tech stack

Python, pandas, Streamlit, Matplotlib and Seaborn. The repository also contains an experimental voice-assistant workflow in `main.py`, `voice.py` and `apps.py`; that workflow may require additional OS-specific setup.

## Run locally

1. Clone this repository and open its folder in a terminal.
2. Create and activate a virtual environment.
3. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the dashboard:

   ```bash
   streamlit run dashboard.py
   ```

5. Upload a CSV file in the browser.

## Repository files

| File | Purpose |
|---|---|
| `dashboard.py` | CSV-upload EDA dashboard |
| `eda.py` | Matplotlib/Seaborn chart helper functions |
| `main.py` | Experimental voice-driven analysis script |
| `voice.py`, `apps.py` | Voice and desktop-application helpers |

## Current limitations

- The voice assistant uses speech recognition and desktop automation; behaviour depends on microphone permissions, installed applications and operating system.
- Chart helpers in `eda.py` currently expect the Amazon-style columns used in the original dataset.
- No automated test suite or deployment workflow is included yet.

## Next improvements

- Add schema-aware chart selection and input validation.
- Add unit tests for data cleaning and chart helpers.
- Add a sample, license-cleared dataset and dashboard screenshots.
- Deploy the Streamlit app and document the live URL.

## Author

Srividhya Yammani
