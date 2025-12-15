import os
import re
import subprocess
import google.generativeai as genai
from config import GEMINI_API_KEY

# ---------- GEMINI ----------
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

# ---------- GEMINI SAFE CALL ----------
def gemini_answer(prompt):
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        msg = str(e).lower()
        if "quota" in msg or "429" in msg:
            return "__QUOTA__"
        return None


# ---------- LOCAL FILE SEARCH ----------
def find_and_open(target, drive="d"):
    drive_path = f"{drive.upper()}:\\"

    for root, dirs, files in os.walk(drive_path):
        for name in dirs + files:
            if target.lower() == name.lower():
                full_path = os.path.join(root, name)
                os.startfile(full_path)
                return f"{name} opened successfully."

    return "File or folder not found on your system."


# ---------- OFFLINE COMMAND HANDLER ----------
def offline_commands(q):
    q = q.lower()

    # open app
    if "open chrome" in q:
        subprocess.Popen("chrome", shell=True)
        return "Opening Chrome."

    if "open downloads" in q:
        os.startfile(os.path.join(os.path.expanduser("~"), "Downloads"))
        return "Opening Downloads."

    # open file/folder from drive
    m = re.search(r"open (.+) from (\w) drive", q)
    if m:
        name = m.group(1)
        drive = m.group(2)
        return find_and_open(name, drive)

    return None


# ---------- MAIN BRAIN ----------
def ask_ai(query):
    q = query.lower()

    # OFFLINE FIRST
    local = offline_commands(q)
    if local:
        return local

    # GEMINI
    ai_reply = gemini_answer(query)

    if ai_reply == "__QUOTA__":
        return (
            "Mera AI brain ka free limit khatam ho gaya hai. "
            "Par main files open kar sakta hoon aur system commands chala sakta hoon."
        )

    if ai_reply:
        return ai_reply

    return "Is command par main abhi sure nahi hoon."
