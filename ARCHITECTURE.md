# NRG Architecture

## System Overview

NRG is a multi-layered personal AI operating system with the following core components:

```
┌─────────────────────────────────────────────────────────┐
│                  USER INTERFACE LAYER                    │
│  Web Dashboard (HTML/CSS/JS) | Voice Interface          │
└────────────────┬────────────────────────────────────────┘
                 │
┌────────────────▼────────────────────────────────────────┐
│              API & ORCHESTRATION LAYER                   │
│  FastAPI Server | Request Router | Middleware           │
└────────────────┬────────────────────────────────────────┘
                 │
    ┌────────────┴────────────┬────────────┬─────────────┐
    │                         │            │             │
┌───▼───────┐   ┌───────────▼──┐   ┌────▼─────┐   ┌──▼─────────┐
│CONSCIOUSNESS│   │INTERACTION    │   │ MEMORY  │   │INTELLIGENCE│
│ENGINE       │   │LAYER          │   │LAYER    │   │ENGINE       │
├─────────────┤   ├───────────────┤   ├────────┤   ├────────────┤
│Inner mono. │   │Emotion detect │   │Persist.│   │AI responses│
│Idle thought│   │Intent infer.  │   │Query   │   │Pattern lrn.│
│Identity mgmt│   │Strategy pick │   │Search  │   │Suggestions │
└─────────────┘   └───────────────┘   └────────┘   └────────────┘
                 │
┌────────────────▼────────────────────────────────────────┐
│                    DATA LAYER                            │
│  memory.json | graph.json | identity.json | tasks.json  │
│  timeline.json | idle_thoughts.json                     │
└─────────────────────────────────────────────────────────┘
```

## Module Breakdown

### 1. Consciousness Engine (`consciousness_engine.py`)
**Purpose:** Implements autonomous thinking and identity management

**Key Functions:**
- `get_inner_monologue()` - Private thinking before response
- `idle_thought_loop()` - Background autonomous thoughts
- `load_identity()` - Retrieve NRG personality configuration
- `save_thought()` - Store idle thoughts for reflection

**Data Files:**
- `identity.json` - NRG's personality, beliefs, goals
- `idle_thoughts.json` - History of background thoughts

### 2. Emotion Engine (`emotion_engine.py`)
**Purpose:** Real-time emotional intelligence

**Key Functions:**
- `detect_emotion()` - Classify user emotional state
- `infer_intent()` - Determine user's action intent
- `classify_response_strategy()` - Select interaction approach

**Emotional States Detected:**
- critical (self-harm risk) → URGENT support
- frustrated → Direct, solution-focused
- high (motivated) → Match intensity
- temptation → Interrupt distraction
- confused → Clarify step-by-step
- low (depressed) → Gentle encouragement
- neutral → Balanced, friendly

### 3. Memory Manager (`memory_manager.py`)
**Purpose:** Persistent conversation and context storage

**Key Functions:**
- `save_memory()` - Store conversation entries
- `load_memory()` - Retrieve full history
- `search_memory()` - Query by keywords
- `get_memory_by_domain()` - Filter by topic
- `get_memory_stats()` - Analyze patterns

**Data Structure:**
```json
{
  "timestamp": "2026-04-26T10:30:00",
  "user": "user message",
  "nrg": "ai response",
  "domain": "productivity",
  "intent": "action",
  "emotion": "high"
}
```

### 4. Neural Graph (`neural_graph.py`)
**Purpose:** Build semantic association network

**Key Functions:**
- `update_graph()` - Add node associations
- `get_strong_patterns()` - Find high-confidence edges
- `get_related_nodes()` - Find associated topics
- `visualize_graph_structure()` - Export for visualization

**Graph Format:**
```json
{
  "productivity": {
    "focus": 5,
    "discipline": 8,
    "goals": 3
  },
  "focus": {
    "productivity": 5,
    "deep_work": 7
  }
}
```

### 5. Task Planner (`task_planner.py`)
**Purpose:** AI-powered productivity management

**Key Functions:**
- `generate_daily_plan()` - AI creates task list with carry-forwards
- `grade_day()` - Performance evaluation (S/A/B/C/D)
- `complete_task()` - Mark task done
- `get_performance_history()` - Track streaks

**Task Structure:**
```json
{
  "tasks": [
    {
      "title": "Deep work session",
      "priority": "high",
      "estimated_duration": "2 hours",
      "status": "pending"
    }
  ],
  "focus_area": "Main objective"
}
```

### 6. AI Engine (`ai_engine/gpt_client.py`, `ai_engine/prompt_builder.py`)
**Purpose:** LLM integration and prompt engineering

**Key Functions:**
- `get_ai_response()` - Call OpenRouter API
- `build_prompt()` - Inject context into prompts
- `build_system_prompt()` - Define NRG behavior
- `get_ai_response_streaming()` - Real-time output

**Prompt Context Injection:**
- Current emotional state
- Recent memory (last 3 interactions)
- Active goals
- Identity/personality
- Domain-specific instructions

### 7. API Server (`api_server.py`)
**Purpose:** FastAPI web service exposing all functions

**Endpoints:**
```
POST  /api/chat              # Send message
GET   /api/memory            # Get all memories
GET   /api/memory/stats      # Memory statistics
GET   /api/memory/search     # Search memories

GET   /api/tasks/today       # Today's plan
POST  /api/tasks/complete    # Mark task done
GET   /api/tasks/grade       # Performance grade

GET   /api/graph             # Raw graph data
GET   /api/graph/visualization # Vis.js format
GET   /api/graph/timeline    # Event history

GET   /api/consciousness/identity # NRG personality
GET   /api/consciousness/thoughts # Idle thoughts
```

## Data Flow

### Chat Interaction Flow
```
User Input
    ↓
Emotion Detection Engine
    ↓
Inner Monologue Generation
    ↓
Get Recent Memory Context
    ↓
Build Contextual Prompt
    ↓
Call AI Engine (OpenRouter)
    ↓
Save to Memory
    ↓
Update Neural Graph
    ↓
Return Response to User
```

### Background Consciousness Flow
```
Idle Loop (every 5 mins)
    ↓
Load Identity & Recent Memory
    ↓
Generate Autonomous Thought Prompt
    ↓
Call AI Engine
    ↓
Save Thought to History
    ↓
Sleep 5 mins
    ↓
Repeat
```

## Configuration

### config.json Structure
```json
{
  "openrouter_api_key": "sk-or-v1-...",
  "obsidian_vault_path": "/path/to/vault",
  "ai_name": "NRG",
  "ai_persona": "dominant, high-energy",
  "web_server_port": 8000,
  "voice_enabled": true,
  "consciousness_enabled": true
}
```

## Technology Stack

- **Backend:** Python 3.8+, FastAPI, Uvicorn
- **AI/LLM:** OpenRouter API, GPT models
- **Frontend:** Vanilla HTML/CSS/JavaScript
- **Data Storage:** JSON files (can be upgraded to SQLite/PostgreSQL)
- **Graph Visualization:** Vis.js (optional)
- **Speech:** Whisper (speech-to-text), pyttsx3 (TTS)

## Scalability Considerations

### Current Limitations
- Single JSON file storage (suitable for <10k entries)
- In-memory graph (refreshed on startup)
- No authentication/multi-user support
- Single-threaded message processing

### Future Improvements
1. **Database Migration:** SQLite → PostgreSQL for persistence
2. **Distributed Processing:** Redis for concurrent requests
3. **Advanced NLP:** Transformer-based emotion/intent detection
4. **Voice Pipeline:** Real-time streaming with Pipecat
5. **Mobile Integration:** Telegram Bot or PWA wrapper
6. **Advanced Visualization:** 3D neural graph with Three.js
7. **Multi-user Support:** User isolation and preferences

## Performance Metrics

- Emotion detection: ~50ms
- Inner monologue generation: ~2-3s (API dependent)
- Neural graph update: ~10ms
- Memory save: ~5ms
- Full chat response: ~3-5s (API latency dominant)

---

**Note:** This architecture is designed for autonomous expansion. NRG can add new subsystems and integrate with external APIs without core changes.
