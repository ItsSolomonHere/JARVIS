#!/bin/bash
# ─────────────────────────────────────────────────────────────
# J.A.R.V.I.S. Setup Script — Ubuntu
# Run once: bash setup.sh
# ─────────────────────────────────────────────────────────────

set -e

CYAN='\033[0;36m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

info()    { echo -e "${CYAN}[JARVIS]${NC} $1"; }
success() { echo -e "${GREEN}[✓]${NC} $1"; }
warn()    { echo -e "${YELLOW}[!]${NC} $1"; }
error()   { echo -e "${RED}[✗]${NC} $1"; exit 1; }

echo ""
echo -e "${CYAN}╔══════════════════════════════════════╗${NC}"
echo -e "${CYAN}║     J.A.R.V.I.S.  Setup Script      ║${NC}"
echo -e "${CYAN}╚══════════════════════════════════════╝${NC}"
echo ""

# ── 1. System packages ───────────────────────────────────────
info "Updating system packages..."
sudo apt update -y && sudo apt upgrade -y
sudo apt install -y python3 python3-pip python3-venv git ffmpeg \
                    portaudio19-dev espeak espeak-data libespeak-dev \
                    build-essential curl
success "System packages installed."

# ── 2. Ollama ────────────────────────────────────────────────
if ! command -v ollama &>/dev/null; then
    info "Installing Ollama..."
    curl -fsSL https://ollama.com/install.sh | sh
    success "Ollama installed."
else
    success "Ollama already installed."
fi

# Start Ollama in background if not running
if ! pgrep -x "ollama" > /dev/null; then
    info "Starting Ollama service..."
    ollama serve &>/tmp/ollama.log &
    sleep 3
fi

# ── 3. Pull AI model ─────────────────────────────────────────
info "Pulling phi3 model (lightweight, great for MacBook Pro 2014)..."
ollama pull phi3
success "phi3 model ready."

warn "Optional: run 'ollama pull llama3' later if you want the larger model."

# ── 4. Python virtual environment ────────────────────────────
info "Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate
success "Virtual environment active."

# ── 5. Python dependencies ───────────────────────────────────
info "Installing Python libraries..."
pip install --upgrade pip
pip install -r requirements.txt
success "Python libraries installed."

# ── 6. Test audio ────────────────────────────────────────────
info "Testing audio devices..."
python3 -c "import sounddevice as sd; print('  Microphones:', [d['name'] for d in sd.query_devices() if d['max_input_channels'] > 0])" || warn "No mic detected — check your audio settings."

# ── 7. Make launcher executable ──────────────────────────────
chmod +x launch.sh
success "Launcher script ready."

echo ""
echo -e "${GREEN}╔══════════════════════════════════════╗${NC}"
echo -e "${GREEN}║         Setup Complete!               ║${NC}"
echo -e "${GREEN}╚══════════════════════════════════════╝${NC}"
echo ""
echo -e "  To start JARVIS with voice:    ${CYAN}bash launch.sh${NC}"
echo -e "  To start without voice:        ${CYAN}bash launch.sh --no-voice${NC}"
echo ""
