import pyttsx3


def speak(text):
    try:
        engine = pyttsx3.init()

        engine.setProperty("rate", 180)
        engine.setProperty("volume", 1.0)

        print(f"Optimus: {text}")

        engine.say(text)
        engine.runAndWait()
        engine.stop()

    except Exception as e:
        print(f"TTS Error: {e}")