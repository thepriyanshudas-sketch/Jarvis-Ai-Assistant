import pyttsx3
import speech_recognition as sr

# -------- GLOBAL STATE --------
speech_buffer = []
resume_index = 0
interrupted = False


# -------- STOP DETECTION --------
def check_for_stop():
    r = sr.Recognizer()
    r.energy_threshold = 300
    r.pause_threshold = 0.6

    try:
        with sr.Microphone() as source:
            audio = r.listen(source, timeout=0.7, phrase_time_limit=1)
            command = r.recognize_google(audio).lower()
            return any(word in command for word in ["stop", "ruk"])
    except:
        return False


# -------- SPEAK (INTERRUPT + RESUME READY) --------
def speak(text):
    global speech_buffer, resume_index, interrupted

    engine = pyttsx3.init("sapi5")
    engine.setProperty("rate", 160)

    speech_buffer = text.split(". ")
    interrupted = False

    for i in range(resume_index, len(speech_buffer)):
        engine.say(speech_buffer[i])
        engine.runAndWait()

        if check_for_stop():
            engine.stop()
            resume_index = i + 1
            interrupted = True
            print("Speech interrupted.")
            return

    # finished fully
    resume_index = 0
    interrupted = False


# -------- RESUME SPEAK --------
def resume_speaking():
    global speech_buffer, resume_index, interrupted

    if not interrupted or resume_index >= len(speech_buffer):
        return False

    engine = pyttsx3.init("sapi5")
    engine.setProperty("rate", 160)

    for i in range(resume_index, len(speech_buffer)):
        engine.say(speech_buffer[i])
        engine.runAndWait()

        if check_for_stop():
            engine.stop()
            resume_index = i + 1
            interrupted = True
            print("Speech interrupted again.")
            return True

    resume_index = 0
    interrupted = False
    return True


# -------- LISTEN --------
def listen():
    r = sr.Recognizer()
    r.energy_threshold = 300
    r.pause_threshold = 0.8

    try:
        with sr.Microphone() as source:
            print("Listening...")
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
    except:
        return ""

    try:
        command = r.recognize_google(audio)
        print("You:", command)
        return command.lower()
    except:
        return ""
