import webbrowser
import math
import speech_recognition as sr
import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 150)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio).lower()
        print(f"You said: {command}")
        return command
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Speech service is unavailable.")
        return ""

def jarvis():
    speak("Jarvis Assistant Ready. Say a command.")
    while True:
        command = listen()

        if "exit" in command or "quit" in command:
            speak("Goodbye!")
            break

        elif "open whatsapp" in command:
            webbrowser.open("https://web.whatsapp.com")
            speak("Opening WhatsApp.")

        elif "open youtube" in command:
            webbrowser.open("https://www.youtube.com")
            speak("Opening YouTube.")

        elif "search" in command:
            query = command.replace("search", "").strip()
            if query:
                webbrowser.open(f"https://www.google.com/search?q={query}")
                speak(f"Searching Google for {query}.")
            else:
                speak("What should I search for?")

        elif "calculate" in command:
            expr = command.replace("calculate", "").strip()
            try:
                result = eval(expr, {"__builtins__": None}, math.__dict__)
                speak(f"The result is {result}")
            except Exception as e:
                speak("Sorry, I couldn't calculate that.")

        else:
            speak("I didn't understand that. Try again.")

if __name__ == "__main__":
    jarvis()
