import pyttsx3

engine = pyttsx3.init()

#text = "hello Srividhya"
def speak(text):

    engine.say(text)

    engine.runAndWait()

speak("hello  how are you")