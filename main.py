import pandas as pd

import time

from voice import take_command
from voice import speak

from eda import show_histogram
from eda import show_heatmap
from eda import show_scatter
from eda import show_bar
from eda import show_pie
from eda import show_box

from apps import open_chrome
from apps import open_notepad
from apps import open_calculator
from apps import open_youtube
#from eda import show_line


# LOAD DATASET
df = pd.read_csv(
    r"C:\Users\user\Downloads\amazon.csv\amazon.csv"
)

# CLEAN DATA
df['actual_price'] = (
    df['actual_price']
    .astype(str)
    .str.replace('₹', '', regex=False)
    .str.replace(',', '', regex=False)
)

#df['actual_price'] = pd.to_numeric(
    #df['actual_price'],
    #errors='coerce'
#)
df['rating'] = pd.to_numeric(
    df['rating'],
    errors='coerce'
)

# AI LOOP
while True:

    command = take_command()

    time.sleep(1)

    # GREETINGS

    if  command == "hi":

        speak("Hello Srividhya, how are you")

    elif "how are you" in command:

        speak("I am fine Srividhya. How about you")
    elif "i love you moon" in command:
        speak("I love you vijulu ")

    

    # CHARTS

    elif "hist" in command:

        speak("Opening histogram srividhya")

        show_histogram(df)

    elif "heat" in command:

        speak(
            "Okay Srividhya, I am opening heatmap"
        )

        show_heatmap(df)

    elif "line" in command:

        speak(
            "Okay Sriya, I am opening line chart"
        )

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
    elif "average rating" in command:

     avg = df['rating'].mean()

     speak(
        f"Average rating is {avg}"
     )
    elif "maximum price" in command:

     max_price = df['actual_price'].max()

     speak(
        f"Maximum price is {max_price}"
     )
    elif "minimum price" in command:

     min_price = df['actual_price'].min()

     speak(
        f"Minimum price is {min_price}"
     )
    elif "total products" in command:

     total = df['product_name'].count()

     speak(
        f"Total products are {total}"
     )
    #elif "average discount" in command:

     #avg_discount = (
        #df['discount_percentage']
        #.mean()
    # )

     #speak(
        #f"Average discount is {avg_discount}"
    # )
    # EXIT

    elif "bye" in command:

        speak("Goodbye Srividhya")

        break

    else:

        speak(
            "Sorry Srividhya, I did not understand"
        )


    