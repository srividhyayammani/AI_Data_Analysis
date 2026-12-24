"""Optional voice-controlled Amazon dataset exploration assistant."""
import argparse
import time
from pathlib import Path

import pandas as pd

from eda import (
    show_histogram, show_heatmap, show_scatter, show_bar,
    show_pie, show_box, show_line,
)
from apps import open_chrome, open_notepad, open_calculator, open_youtube


def load_dataset(csv_path):
    """Load an Amazon-style CSV and normalize common numeric fields."""
    path = Path(csv_path).expanduser()
    if not path.is_file():
        raise FileNotFoundError(
            f"Dataset not found: {path}. Pass its location with --data."
        )
    frame = pd.read_csv(path)
    for column in ("actual_price", "discounted_price"):
        if column in frame.columns:
            frame[column] = pd.to_numeric(
                frame[column].astype(str).str.replace("₹", "", regex=False)
                .str.replace(",", "", regex=False).str.strip(),
                errors="coerce",
            )
    if "rating" in frame.columns:
        frame["rating"] = pd.to_numeric(frame["rating"], errors="coerce")
    return frame


def run_assistant(df):
    """Run the experimental voice-driven data exploration loop."""
    # Audio packages are optional; importing this module must not require them.
    from voice import take_command, speak

    speak("Voice assistant is ready. Say help to hear available commands.")
    while True:
        command = take_command()
        time.sleep(0.3)
        try:
            if command in {"bye", "exit", "quit"}:
                speak("Goodbye")
                break
            elif command in {"help", "commands"}:
                speak("Try histogram, heatmap, line, scatter, bar, pie, box, average rating, maximum price, minimum price, total products, or bye.")
            elif command == "hi":
                speak("Hello. How can I help?")
            elif "hist" in command:
                show_histogram(df)
            elif "heat" in command:
                show_heatmap(df)
            elif "line" in command:
                show_line(df)
            elif "scatter" in command:
                show_scatter(df)
            elif "bar" in command:
                show_bar(df)
            elif "pie" in command:
                show_pie(df)
            elif "box" in command:
                show_box(df)
            elif "chrome" in command:
                open_chrome()
            elif "notepad" in command:
                open_notepad()
            elif "calculator" in command:
                open_calculator()
            elif "youtube" in command:
                open_youtube()
            elif "average rating" in command and "rating" in df:
                speak(f"Average rating is {df['rating'].mean():.2f}")
            elif "maximum price" in command and "actual_price" in df:
                speak(f"Maximum price is {df['actual_price'].max():.2f}")
            elif "minimum price" in command and "actual_price" in df:
                speak(f"Minimum price is {df['actual_price'].min():.2f}")
            elif "total products" in command and "product_name" in df:
                speak(f"Total products are {df['product_name'].count()}")
            elif command:
                speak("Sorry, I did not understand that command.")
        except (KeyError, ValueError) as exc:
            speak(str(exc))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", default="amazon.csv", help="Path to the Amazon CSV dataset")
    args = parser.parse_args()
    try:
        dataset = load_dataset(args.data)
    except (OSError, ValueError, pd.errors.ParserError) as exc:
        raise SystemExit(str(exc))
    run_assistant(dataset)


if __name__ == "__main__":
    main()
