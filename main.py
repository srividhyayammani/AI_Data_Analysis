import pandas as pd
import time

from voice import take_command, speak
from eda import (
    show_histogram, show_heatmap, show_scatter, show_bar,
    show_pie, show_box, show_line,
)
from apps import open_chrome, open_notepad, open_calculator, open_youtube

# Load data from the project folder rather than a personal Windows path.
df = pd.read_csv("amazon.csv")

# Clean numeric columns before calculations and charts.
for column in ("actual_price", "discounted_price"):
    if column in df.columns:
        df[column] = pd.to_numeric(
            df[column].astype(str).str.replace("₹", "", regex=False)
            .str.replace(",", "", regex=False).str.strip(),
            errors="coerce",
        )

if "rating" in df.columns:
    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")


def run_assistant():
    """Run the experimental voice-driven data exploration loop."""
    while True:
        command = (take_command() or "").lower().strip()
        time.sleep(0.5)

        if command == "hi":
            speak("Hello, how are you?")
        elif "how are you" in command:
            speak("I am fine. How about you?")
        elif "hist" in command:
            speak("Opening histogram")
            show_histogram(df)
        elif "heat" in command:
            speak("Opening heatmap")
            show_heatmap(df)
        elif "line" in command:
            speak("Opening line chart")
            show_line(df)
        elif "scatter" in command:
            speak("Opening scatter plot")
            show_scatter(df)
        elif "bar" in command:
            speak("Opening bar chart")
            show_bar(df)
        elif "pie" in command:
            speak("Opening pie chart")
            show_pie(df)
        elif "box" in command:
            speak("Opening box plot")
            show_box(df)
        elif "chrome" in command:
            speak("Opening Chrome")
            open_chrome()
        elif "notepad" in command:
            speak("Opening Notepad")
            open_notepad()
        elif "calculator" in command:
            speak("Opening Calculator")
            open_calculator()
        elif "youtube" in command:
            speak("Opening YouTube")
            open_youtube()
        elif "average rating" in command and "rating" in df:
            speak(f"Average rating is {df['rating'].mean():.2f}")
        elif "maximum price" in command and "actual_price" in df:
            speak(f"Maximum price is {df['actual_price'].max():.2f}")
        elif "minimum price" in command and "actual_price" in df:
            speak(f"Minimum price is {df['actual_price'].min():.2f}")
        elif "total products" in command and "product_name" in df:
            speak(f"Total products are {df['product_name'].count()}")
        elif command in {"bye", "exit", "quit"}:
            speak("Goodbye")
            break
        else:
            speak("Sorry, I did not understand that command.")


if __name__ == "__main__":
    run_assistant()
