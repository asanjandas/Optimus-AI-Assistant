from core.listener import listen
from core.speaker import speak
from core.brain import ask_ai
from skills.open_app import open_application
from skills.system_control import (
    take_screenshot,
    lock_pc
)


def start():
    speak("Hello. I am Optimus.")

    while True:
        command = listen()

        if not command:
            continue

        if command in [
            "exit",
            "quit",
            "goodbye"
        ]:
            speak("Goodbye.")
            break

        elif command.startswith("open "):
            app_name = command.replace(
                "open ",
                "",
                1
            ).strip()

            success = open_application(
                app_name
            )

            if success:
                speak(
                    f"Opening {app_name}"
                )
            else:
                speak(
                    f"I could not find "
                    f"{app_name}"
                )

        elif command == "take screenshot":
            take_screenshot()
            speak("Screenshot saved.")

        elif command == "lock":
            speak("Locking computer.")
            lock_pc()

        else:
            response = ask_ai(command)
            speak(response)