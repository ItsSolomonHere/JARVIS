#!/bin/bash
# ─────────────────────────────────────
# J.A.R.V.I.S. Launcher
# Usage: bash launch.sh [--no-voice]
# ─────────────────────────────────────

CYAN='\033[0;36m'
NC='\033[0m'

# Ensure we're in the jarvis directory
cd "$(dirname "$0")"

# Activate virtual environment
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
else
    echo "Virtual environment not found. Run: bash setup.sh"
    exit 1
fi

# Ensure Ollama is running
if ! pgrep -x "ollama" > /dev/null; then
    echo -e "${CYAN}[JARVIS]${NC} Starting Ollama service..."
    ollama serve &>/tmp/ollama.log &
    sleep 2
fi

echo -e "${CYAN}[JARVIS]${NC} Initializing systems..."

# Launch JARVIS
python3 main.py "$@"
