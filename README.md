# NRG: Personal AI Operating System

A sophisticated, full-stack personal AI OS built with Python and FastAPI. NRG acts as an intelligent autonomous agent that monitors productivity, manages your schedule, detects emotions, maintains persistent memory, and orchestrates complex multi-modal interactions.

## 🔥 Core Features

### 1. **Consciousness Engine**
- Inner monologue (private chain-of-thought reasoning before responses)
- Autonomous idle thought loops while you're away
- Dynamic personality that learns and evolves
- Emotional state tracking and response adaptation

### 2. **Emotion Detection & Intent Recognition**
- Real-time emotional state classification (critical, frustrated, high energy, tempted, confused, avoidant, neutral)
- Negation-aware signal detection
- Intent classification (seeking, action request, inquiry, scheduling, etc.)
- Adaptive response strategy based on emotional context

### 3. **Task & Productivity Management**
- AI-powered daily task planning with carry-forward logic
- Automatic task grading (S-tier to D-tier performance)
- Streak tracking for habit consistency
- Daily summaries written to Obsidian vault

### 4. **Persistent Memory & Knowledge Graph**
- Obsidian vault integration for semantic memory storage
- Neural graph for pattern detection and association
- Chronological timeline tracking
- Automatic memory recall during conversations

### 5. **Multi-Modal Interaction**
- Voice input/output support (Whisper ASR, TTS)
- Web dashboard with real-time 3D neural graph visualization
- Email automation (Gmail integration)
- Calendar synchronization
- OS control (browser automation, file management)

### 6. **AI Engine**
- OpenRouter API integration (auto-selects best available model)
- Dynamic prompt building with emotional context injection
- Real-time response generation
- Natural, human-like conversation style

## 🏗️ Architecture

```
NRG/
├── analyzer/              # Core Python backend
│   ├── main.py           # Entry point
│   ├── ai_engine/        # AI/LLM components
│   │   ├── gpt_client.py
│   │   └── prompt_builder.py
│   ├── consciousness_engine.py
│   ├── emotion_engine.py
│   ├── memory_manager.py
│   ├── neural_graph.py
│   ├── task_planner.py
│   ├── obsidian_sync.py
│   ├── api_server.py     # FastAPI web server
│   └── ui/               # Frontend assets
│       ├── index.html
│       ├── script.js
│       └── style.css
└── models/               # Speech recognition models (Vosk)
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- OpenRouter API key
- (Optional) Google Calendar & Gmail API credentials

### Installation

```bash
# Clone the repository
git clone <your-repo>
cd NRG

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp config.example.json config.json
# Edit config.json with your API keys
```

### Running NRG

```bash
# Start the FastAPI server + consciousness loop
python analyzer/main.py
```

The web dashboard will be available at `http://127.0.0.1:8000`

## 📊 Key Components

### Consciousness Engine (`consciousness_engine.py`)
```python
from consciousness_engine import get_inner_monologue, idle_thought_loop

# NRG thinks before responding
thought = get_inner_monologue("user input")

# Background autonomous thinking
idle_thought_loop()  # Runs as background daemon
```

### Emotion Detection (`emotion_engine.py`)
```python
from emotion_engine import detect_emotion

result = detect_emotion("I'm feeling really frustrated with this bug")
# Returns: {"emotion": "frustrated", "intent": "...", "intensity": "..."}
```

### Task Planning (`task_planner.py`)
```python
from task_planner import get_todays_plan, complete_task, grade_day

plan = get_todays_plan()
complete_task(task_id)
grade = grade_day()  # Returns S/A/B/C/D tier
```

### Neural Graph (`neural_graph.py`)
```python
from neural_graph import update_graph, get_strong_patterns

# Build associative graph from conversation topics
update_graph(["productivity", "focus", "deep_work"])

# Get patterns with high confidence
patterns = get_strong_patterns(threshold=3)
```

### Memory Management (`memory_manager.py`)
```python
from memory_manager import load_memory, save_memory

# Save structured memory entry
save_memory({
    "user": "...",
    "nrg": "...",
    "domain": "productivity",
    "intent": "seeking",
    "emotion": "high"
})

# Load conversation history
history = load_memory()
```

## 🎨 Design Philosophy

**NRG Aesthetic:**
- Dark glassmorphism UI with crimson-pink & cyan-blue neon accents
- Martial arts geometry inspiration
- 3D neural visualization (Vis.js + Canvas)
- Matrix-style terminal aesthetic
- Red Team mentality: direct, assertive, zero-hesitation

**Tone & Personality:**
- Dominant, high-energy intelligence
- No apologies, no fluff
- Inspired by Akaza (Demon Slayer) discipline
- Acts as extension of your brain, not subservient assistant

## 📈 Roadmap

- [ ] Mobile integration (Telegram Bot / PWA)
- [ ] Real-time location tracking
- [ ] Push notification system
- [ ] Advanced voice call interception
- [ ] Behavioral interruption engine
- [ ] Extended Obsidian graph visualization
- [ ] Multi-user support
- [ ] Advanced pattern learning

## ⚙️ Configuration

Create `config.json`:
```json
{
  "openrouter_api_key": "your_key_here",
  "google_calendar_credentials": "path/to/credentials.json",
  "gmail_credentials": "path/to/gmail_token.json",
  "obsidian_vault_path": "path/to/vault",
  "ai_name": "NRG",
  "ai_persona": "dominant, high-energy, disciplined",
  "web_server_port": 8000
}
```

## 🔐 Security Notes

- All credentials should be stored in `.env` or `config.json`
- Never commit API keys or personal tokens to version control
- Use environment variables for sensitive data
- Consider end-to-end encryption for memory storage

## 📝 License

MIT License - See LICENSE file for details

## 🤝 Contributing

Contributions welcome! Please ensure all code follows the NRG philosophy:
- Efficient, no fluff
- Well-documented
- Maintains the dark aesthetic
- Pushes toward autonomous agent capabilities

## 🎯 Vision

NRG represents the future of personal computing: an AI that doesn't serve you, but partners with you. It monitors, learns, adapts, and actively pushes toward your goals. It has personality, discipline, and agency.

The goal is a seamless extension of human cognition—a true operating system for the mind.

---

**Questions or contributions?** Open an issue or submit a PR.

**Built with:** Python • FastAPI • OpenRouter • Obsidian • Vis.js • Whisper
