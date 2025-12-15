from speech import speak, listen,resume_speaking
from brain import ask_ai
import time
import os
listening_mode = False

time.sleep(10)  # wait for other systems to initialize  

WAKE_WORDS = ["hey jarvis", "jarvis"]

speak("Hello, Jarvis here. How can I help you?")


has_spoken = False

listening_mode = False


while True:
    command = listen()
    if not command:
        continue

    print("Heard:", command)

    # wake word check
    if any(wake in command for wake in WAKE_WORDS):

        # 🔹 query yahin banti hai
        query = command
        for wake in WAKE_WORDS:
            query = query.replace(wake, "").strip()

        # ---- RESUME SPEAKING (NOW SAFE) ----
        if "continue" in query or "resume" in query:
            if resume_speaking():
                continue
            else:
                speak("There is nothing to continue.")
                continue

        # ---- SHUTDOWN ----
        if "shutdown" in query or "exit" in query:
            speak("Shutting down. Goodbye.")
            break

        # ---- NORMAL AI FLOW ----
        if not query:
            continue

        print("Command received:", query)
        reply = ask_ai(query)
        speak(reply)


