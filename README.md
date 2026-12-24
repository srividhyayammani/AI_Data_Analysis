# AI Data Analysis

An interactive exploratory data analysis (EDA) application built with Python, pandas, Matplotlib, Seaborn and Streamlit. Upload a CSV file to inspect its structure, data quality, descriptive statistics and relationships between numeric columns. A separate optional voice assistant can explore a compatible Amazon product dataset through spoken chart commands.

> **Project type:** Data analytics / EDA application. This repository does not currently train or serve a machine-learning model; it is presented honestly as a data-analysis project within an AI/ML portfolio.

## Dashboard features

- Upload a CSV file directly in the browser; no machine-specific dataset path is required.
- Inspect row count, column count and duplicate rows.
- Review each column's data type, missing-value count/percentage and unique-value count.
- Download a reusable CSV data-quality report.
- View descriptive statistics for numeric columns.
- Explore numeric columns with histogram bins and categorical columns with their most frequent values.
- Compare two numeric columns with a scatter chart.
- Handle unreadable and empty CSV files with clear messages.

## Run the dashboard

Python 3.10 or newer is recommended.

```bash
git clone https://github.com/srividhyayammani/AI_Data_Analysis.git
cd AI_Data_Analysis
git checkout portfolio/improvements-dec-2026
python -m venv .venv
```

Activate the environment:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Install dependencies and launch the app:

```bash
python -m pip install -r requirements.txt
streamlit run dashboard.py
```

Open the local URL printed by Streamlit and upload a CSV file.

## Tests

Install development dependencies and run the automated unit tests:

```bash
python -m pip install -r requirements-dev.txt
pytest -q
```

Tests cover reusable chart helpers, data-quality reporting, column distributions, dataset loading and numeric-field normalization. GitHub Actions runs Python syntax checks and the unit tests on pushes to the portfolio branch and on pull requests targeting `main`.

## Built-in synthetic sample

The dashboard includes `data/synthetic_amazon_sample.csv`, a small fictional Amazon-style product dataset. Choose **Built-in synthetic Amazon sample** in the dashboard to test the preview, data-quality report, numeric summary and charts without uploading a file. The sample is generated for software testing only; it is not scraped from Amazon and must not be presented as real customer or sales data.

Regenerate the sample (optional):

```bash
python scripts/generate_synthetic_amazon.py
```

## Optional voice assistant

The voice assistant is experimental, separate from the dashboard and not required to run it. It uses a microphone, speech recognition, text-to-speech and desktop shortcuts.

```bash
python -m pip install -r requirements-voice.txt
python main.py --data path/to/amazon.csv
```

The voice assistant expects an Amazon-style CSV with columns such as `rating`, `actual_price`, `discounted_price` and `product_name`. Microphone support may require a working PortAudio/PyAudio installation and OS microphone permissions. The speech recogniser uses Google's online recognition service.

## Project structure

| File | Purpose |
|---|---|
| `dashboard.py` | Main Streamlit CSV-upload EDA application |
| `dashboard_utils.py` | Reusable data-quality and distribution helpers |
| `eda.py` | Reusable Matplotlib and Seaborn chart functions |
| `main.py` | Optional voice-controlled analysis entry point and CSV loader |
| `voice.py` | Microphone input and text-to-speech helpers |
| `apps.py` | Optional desktop application shortcuts |
| `tests/` | Automated tests for chart helpers, data quality and dataset loading |
| `requirements.txt` | Core dashboard dependencies |
| `requirements-dev.txt` | Core and test dependencies |
| `requirements-voice.txt` | Optional voice dependencies |

## Limitations and responsible use

- EDA describes the uploaded dataset; it does not establish causation or predictive accuracy.
- This project currently does not include model training, prediction APIs, or an ML evaluation benchmark.
- Do not upload confidential, personal or otherwise sensitive data unless you have permission and an appropriate privacy basis.
- The voice assistant depends on compatible dataset columns and local audio/device configuration.

## Validation status

Automated tests and GitHub Actions have been added. The dashboard still needs a local end-to-end run with a real dataset, and the optional microphone workflow needs testing on a machine with audio dependencies configured. No dataset-specific findings or performance metrics are claimed here.

## Author

Srividhya Yammani
