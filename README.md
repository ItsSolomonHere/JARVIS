# J.A.R.V.I.S.
### Just A Rather Very Intelligent System
> *"At your service, sir."*

A local Iron Man–style AI assistant for Ubuntu — voice-activated, AI-powered, fully offline.

---

## Quick Start

```bash
# 1. Clone or copy this folder, then:
cd jarvis

# 2. Run the automated setup (installs everything)
bash setup.sh

# 3. Launch JARVIS
bash launch.sh

# Keyboard-only mode (no mic needed)
bash launch.sh --no-voice
```

---

## What It Can Do (Mark 1)

| Command (say or type)         | Action                          |
|-------------------------------|---------------------------------|
| "Jarvis" (wake word)          | Activates listening             |
| "Open browser"                | Opens Chrome / default browser  |
| "Open terminal"               | Opens a new terminal            |
| "Open code"                   | Opens VS Code                   |
| "Screenshot"                  | Takes a screenshot              |
| "Lock screen"                 | Locks your screen               |
| "Battery status"              | Reports battery level           |
| "System status"               | CPU, RAM, disk report           |
| "What time is it?"            | Tells the time                  |
| "What's today's date?"        | Tells the date                  |
| "Shutdown" / "Restart"        | Powers off / reboots            |
| "Goodbye" / "Exit"            | Shuts down JARVIS               |
| *Anything else*               | Answered by local AI (phi3)     |

---

## Stack

| Layer            | Technology                  |
|------------------|-----------------------------|
| AI Brain         | Ollama + phi3 / llama3      |
| Voice Input      | OpenAI Whisper (offline)    |
| Fallback Input   | Google Speech Recognition   |
| Text-to-Speech   | pyttsx3 (offline)           |
| Wake Word        | Built-in Whisper loop       |
| Automation       | subprocess + psutil         |
| Terminal UI      | Rich                        |

---

## Configuration

Edit the top of `main.py` to customise:

```python
AI_MODEL      = "phi3"       # phi3 | mistral | llama3
VOICE_ENABLED = True         # False = keyboard mode
WAKE_WORD     = "jarvis"     # your trigger word
WHISPER_MODEL = "base"       # tiny | base | small | medium
```

### Model recommendations for MacBook Pro 2014

| RAM    | Recommended model |
|--------|-------------------|
| 8 GB   | phi3 or mistral   |
| 16 GB  | llama3:8b         |

---

## Folder Structure

```
jarvis/
├── main.py           ← entry point (all Mark 1 logic)
├── requirements.txt  ← Python dependencies
├── setup.sh          ← automated installer
├── launch.sh         ← start script
├── README.md
│
├── brain/            ← Phase 2: modular AI logic
├── voice/            ← Phase 3: advanced voice pipeline
├── commands/         ← Phase 4: automation modules
├── memory/           ← Phase 5: SQLite / ChromaDB memory
├── gui/              ← Phase 6: React + Tauri HUD
├── automation/       ← Phase 4+: smart workflow scripts
└── models/           ← local model files (if needed)
```

---

## Upgrade Path

| Stage | What to build                              |
|-------|--------------------------------------------|
| ✅ 1  | Terminal AI (keyboard mode)                |
| ✅ 2  | Voice input + TTS                          |
| 🔲 3  | Wake-word activation (OpenWakeWord)        |
| 🔲 4  | Smart automation workflows                 |
| 🔲 5  | Persistent memory (SQLite + ChromaDB)      |
| 🔲 6  | Iron Man HUD (React + Tauri)               |
| 🔲 7  | Vision mode (OpenCV + YOLO)                |
| 🔲 8  | Internet: search, weather, email           |

---

## Troubleshooting

**PyAudio install fails:**
```bash
sudo apt install portaudio19-dev -y
pip install pyaudio
```

**No microphone detected:**
```bash
python3 -c "import sounddevice as sd; print(sd.query_devices())"
# Check Ubuntu Sound Settings → Input
```

**Ollama not responding:**
```bash
ollama serve          # start the service
ollama list           # verify phi3 is downloaded
```

**Whisper is slow:**
Change `WHISPER_MODEL = "tiny"` in `main.py` — much faster on older hardware.

---

## Next Steps

Once Mark 1 works, build these next:

1. `voice/wake_word.py` — OpenWakeWord for always-on detection
2. `commands/workflows.py` — "launch my coding setup" macro
3. `memory/store.py` — SQLite conversation history
4. `gui/` — React + Tauri Iron Man HUD

---

*Part of the Virelo ecosystem.*
