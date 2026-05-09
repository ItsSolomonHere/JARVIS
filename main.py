#!/usr/bin/env python3
"""
J.A.R.V.I.S. — Just A Rather Very Intelligent System
Mark 1 — Terminal AI Assistant with Voice
"""

import os
import sys
import time
import subprocess
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()

# ── Config ───────────────────────────────────────────────────────────────────
JARVIS_NAME   = "Jarvis"
AI_MODEL      = "phi3"        # change to llama3 or mistral if you have more RAM
VOICE_ENABLED = True          # set False to use keyboard only: python main.py --no-voice
WAKE_WORD     = "jarvis"      # lowercase
WHISPER_MODEL = "base"        # tiny | base | small | medium
# ─────────────────────────────────────────────────────────────────────────────

def banner():
    console.print(Panel(
        Text.from_markup(
            "[bold cyan]J.A.R.V.I.S.[/bold cyan]\n"
            "[dim]Just A Rather Very Intelligent System[/dim]\n"
            f"[dim]Model: {AI_MODEL}  |  Wake word: \"{WAKE_WORD}\"  |  "
            f"Voice: {'ON' if VOICE_ENABLED else 'OFF (keyboard mode)'}[/dim]"
        ),
        border_style="cyan",
        padding=(1, 4),
    ))

# ── TTS ───────────────────────────────────────────────────────────────────────
try:
    import pyttsx3
    _tts_engine = pyttsx3.init()
    _tts_engine.setProperty("rate", 165)
    _tts_engine.setProperty("volume", 0.95)
    voices = _tts_engine.getProperty("voices")
    for v in voices:
        if "male" in v.name.lower() or "english" in v.name.lower():
            _tts_engine.setProperty("voice", v.id)
            break
    TTS_AVAILABLE = True
except Exception:
    TTS_AVAILABLE = False

def speak(text: str):
    console.print(f"\n[bold cyan]JARVIS:[/bold cyan] {text}\n")
    if TTS_AVAILABLE:
        try:
            _tts_engine.say(text)
            _tts_engine.runAndWait()
        except Exception:
            pass

# ── AI Brain ──────────────────────────────────────────────────────────────────
SYSTEM_PROMPT = (
    "You are JARVIS, Tony Stark's highly advanced AI assistant. "
    "You are calm, precise, professional, and occasionally dry-witted. "
    "Address the user as 'sir'. "
    "Keep replies concise — 1 to 3 sentences unless more detail is explicitly requested. "
    "When executing system commands, confirm what you are doing. "
    "Never break character."
)

def ask_ai(user_input: str, history: list) -> str:
    try:
        import ollama
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages += history[-10:]
        messages.append({"role": "user", "content": user_input})
        response = ollama.chat(model=AI_MODEL, messages=messages)
        reply = response["message"]["content"].strip()
        history.append({"role": "user",      "content": user_input})
        history.append({"role": "assistant", "content": reply})
        return reply
    except Exception as e:
        return f"I am experiencing a neural link disruption, sir. ({e})"

# ── Voice Input ───────────────────────────────────────────────────────────────
def listen_whisper(timeout: int = 5) -> str:
    import whisper
    import sounddevice as sd
    from scipy.io.wavfile import write as wav_write

    SAMPLE_RATE = 16000
    console.print("[dim cyan]  ◉ Recording...[/dim cyan]", end="\r")
    audio = sd.rec(int(timeout * SAMPLE_RATE), samplerate=SAMPLE_RATE,
                   channels=1, dtype="int16")
    sd.wait()
    tmp = "/tmp/jarvis_audio.wav"
    wav_write(tmp, SAMPLE_RATE, audio)
    wmodel = whisper.load_model(WHISPER_MODEL)
    result = wmodel.transcribe(tmp, fp16=False, language="en")
    return result["text"].strip()

def listen_google() -> str:
    import speech_recognition as sr
    r = sr.Recognizer()
    with sr.Microphone() as source:
        console.print("[dim cyan]  ◉ Listening...[/dim cyan]", end="\r")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source, timeout=8, phrase_time_limit=15)
    return r.recognize_google(audio)

def get_voice_input() -> str:
    try:
        return listen_whisper()
    except Exception:
        try:
            return listen_google()
        except Exception as e:
            console.print(f"[red]Voice error:[/red] {e}")
            return ""

def wait_for_wake_word():
    console.print(f'\n[dim]Waiting for wake word "[bold cyan]{WAKE_WORD}[/bold cyan]"...[/dim]')
    while True:
        snippet = get_voice_input()
        if WAKE_WORD in snippet.lower():
            speak("Yes sir, I am online. How may I assist?")
            return
        time.sleep(0.1)

# ── Built-in Commands ─────────────────────────────────────────────────────────
APP_COMMANDS = {
    "open browser":  ["xdg-open", "https://google.com"],
    "open terminal": ["x-terminal-emulator"],
    "open files":    ["xdg-open", os.path.expanduser("~")],
    "open code":     ["code"],
    "open spotify":  ["spotify"],
    "screenshot":    ["gnome-screenshot"],
    "lock screen":   ["gnome-screensaver-command", "-l"],
}

def check_battery() -> str:
    try:
        import psutil
        b = psutil.sensors_battery()
        if b:
            status = "charging" if b.power_plugged else "on battery"
            return f"Battery is at {b.percent:.0f}% and {status}, sir."
        return "Battery information is unavailable."
    except Exception:
        return "Unable to read battery status."

def check_system() -> str:
    try:
        import psutil
        cpu  = psutil.cpu_percent(interval=1)
        ram  = psutil.virtual_memory()
        disk = psutil.disk_usage("/")
        return (
            f"CPU at {cpu}%, "
            f"RAM {ram.percent}% used with {ram.available // 1024**2} MB free, "
            f"and disk at {disk.percent}% capacity."
        )
    except Exception:
        return "System diagnostics unavailable."

def handle_builtin(text: str):
    t = text.lower()

    for phrase, cmd in APP_COMMANDS.items():
        if phrase in t:
            try:
                subprocess.Popen(cmd)
                label = phrase.replace("open ", "").title()
                return f"Launching {label}, sir."
            except FileNotFoundError:
                return f"I could not locate that application, sir."

    if "battery" in t:
        return check_battery()
    if any(k in t for k in ["system status", "system check", "diagnostic", "how's the system"]):
        return check_system()
    if "what time" in t or "current time" in t:
        return f"The current time is {datetime.now().strftime('%I:%M %p')}, sir."
    if "what day" in t or "today's date" in t or "what date" in t:
        return f"Today is {datetime.now().strftime('%A, %B %d %Y')}, sir."
    if "shutdown" in t or "power off" in t:
        speak("Initiating shutdown sequence, sir.")
        os.system("shutdown now")
        return None
    if "restart" in t or "reboot" in t:
        speak("Rebooting the system, sir.")
        os.system("reboot")
        return None
    if any(k in t for k in ["goodbye", "exit", "quit", "shut down jarvis", "go offline"]):
        speak("Goodbye, sir. JARVIS signing off.")
        sys.exit(0)

    return None  # pass to AI

# ── Main Loop ─────────────────────────────────────────────────────────────────
def run():
    banner()
    history = []
    speak("JARVIS online. All systems nominal. Good to see you, sir.")

    while True:
        try:
            if VOICE_ENABLED:
                wait_for_wake_word()
                console.print("[bold cyan]JARVIS:[/bold cyan] [dim]Awaiting command...[/dim]")
                user_input = get_voice_input()
                if not user_input:
                    speak("I did not catch that, sir. Please repeat.")
                    continue
            else:
                console.print()
                user_input = console.input("[bold yellow]You >[/bold yellow] ").strip()
                if not user_input:
                    continue

            console.print(f"[bold yellow]You:[/bold yellow] {user_input}")

            builtin = handle_builtin(user_input)
            if builtin is not None:
                speak(builtin)
            else:
                console.print("[dim cyan]  ⟳ Thinking...[/dim cyan]", end="\r")
                reply = ask_ai(user_input, history)
                speak(reply)

        except KeyboardInterrupt:
            speak("Goodbye, sir.")
            break
        except Exception as e:
            console.print(f"[red]Error:[/red] {e}")
            speak("I encountered an unexpected error. Recovering, sir.")

if __name__ == "__main__":
    if "--no-voice" in sys.argv:
        VOICE_ENABLED = False
    run()
