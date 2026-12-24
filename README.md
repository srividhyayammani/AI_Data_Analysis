# AI Data Analysis

An interactive exploratory data analysis (EDA) dashboard built with Python, pandas and Streamlit. Upload a CSV file to inspect its structure, data quality, descriptive statistics and relationships between numeric columns. The repository also contains an optional experimental voice-controlled chart assistant.

## Main application

The recommended entry point is `dashboard.py`.

### Features

- Upload a CSV file from the browser (no hard-coded local file path).
- Inspect row count, column count, duplicate rows and data types.
- Review missing-value counts and percentages.
- View descriptive statistics for numeric columns.
- Explore the distribution of a selected column.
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
.venv\\Scripts\\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Install the core dependencies and launch Streamlit:

```bash
python -m pip install -r requirements.txt
streamlit run dashboard.py
```

Open the local URL printed by Streamlit and upload a CSV file.

## Optional voice assistant

The voice assistant is a separate experimental feature and is not required to run the dashboard. It uses a microphone, speech recognition, text-to-speech and desktop shortcuts.

Install the optional packages:

```bash
python -m pip install -r requirements-voice.txt
```

Microphone support may require a working PortAudio/PyAudio installation and OS microphone permissions. Then place your authorised Amazon product dataset at `amazon.csv` in the project directory, or pass its path:

```bash
python main.py --data path/to/amazon.csv
```

The voice assistant's chart commands expect the corresponding Amazon-style columns (such as `rating`, `actual_price`, `discounted_price` and `product_name`). The desktop shortcut commands depend on applications installed on your operating system.

## Project files

| File | Purpose |
|---|---|
| `dashboard.py` | Main Streamlit CSV-upload EDA application |
| `eda.py` | Reusable Matplotlib and Seaborn chart functions |
| `main.py` | Optional voice-controlled analysis entry point |
| `voice.py` | Microphone input and text-to-speech helpers |
| `apps.py` | Optional desktop application shortcuts |
| `requirements.txt` | Core dashboard dependencies |
| `requirements-voice.txt` | Optional voice and chart dependencies |

## Limitations and responsible use

- EDA describes the uploaded dataset; it does not establish causation or predictive accuracy.
- The optional speech recogniser uses Google's online recognition service.
- Do not upload confidential, personal or otherwise sensitive data unless you have permission and an appropriate privacy basis.
- No model training or predictive AI is currently implemented in this project. The project is an EDA application, not an ML prediction system.

## Validation status

The source has been revised to remove machine-specific dataset paths, improve input handling and make chart helpers validate required columns. Run the commands above on your machine to confirm the dashboard and optional microphone workflow in your local environment. Runtime behaviour depends on your Python environment, dataset and OS audio setup.

## Author

Srividhya Yammani
