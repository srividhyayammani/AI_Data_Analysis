"""Optional microphone input and text-to-speech helpers."""
import speech_recognition as sr
import pyttsx3


def speak(text):
    """Print and speak a message; recreate the engine for each message."""
    print("Assistant:", text)
    try:
        engine = pyttsx3.init()
        engine.say(str(text))
        engine.runAndWait()
        engine.stop()
    except Exception as exc:
        print(f"Text-to-speech is unavailable: {exc}")


def take_command(timeout=5, phrase_time_limit=8):
    """Listen once and return recognised text, or an empty string on failure."""
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(
                source, timeout=timeout, phrase_time_limit=phrase_time_limit
            )
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower().strip()
    except sr.WaitTimeoutError:
        speak("I did not hear anything. Please try again.")
    except sr.UnknownValueError:
        speak("I could not understand the audio.")
    except sr.RequestError as exc:
        speak(f"Speech recognition service error: {exc}")
    except (OSError, AttributeError) as exc:
        speak(f"Microphone is unavailable: {exc}")
    return ""
