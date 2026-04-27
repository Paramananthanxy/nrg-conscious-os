# Getting Started with NRG

## Quick Start (5 minutes)

### 1. Clone & Setup
```bash
git clone <your-repo>
cd NRG
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate # Mac/Linux

pip install -r requirements.txt
```

### 2. Configure API Keys
```bash
# Copy example config
cp config.example.json config.json
cp .env.example .env

# Edit config.json and add your OpenRouter API key
# Get free key at: https://openrouter.ai
```

### 3. Run NRG
```bash
# Interactive chat mode
python analyzer/main.py

# Or start web server
python -m uvicorn analyzer.api_server:app --reload
# Then visit http://127.0.0.1:8000
```

## Getting Your OpenRouter API Key

1. Go to [https://openrouter.ai](https://openrouter.ai)
2. Sign up (free tier available)
3. Click "Keys" in dashboard
4. Create new API key
5. Copy and paste into `config.json`

OpenRouter lets you use various models (GPT-4, Claude, Mistral, etc.) with unified API.

## First Steps

### 1. Start Interactive Chat
```bash
python analyzer/main.py
```

Talk to NRG! It will:
- Detect your emotional state
- Generate inner thoughts
- Save conversations
- Build a neural graph of topics
- Improve over time

### 2. View Dashboard
```bash
# Terminal 1: Start API server
python -m uvicorn analyzer.api_server:app --reload

# Terminal 2: Open browser
# Navigate to http://127.0.0.1:8000/static/index.html
```

### 3. Check Your Data
```bash
# View memory
cat analyzer/memory.json | python -m json.tool | head -20

# View neural graph
cat analyzer/graph.json | python -m json.tool

# View tasks
cat analyzer/tasks.json | python -m json.tool

# View identity
cat analyzer/identity.json | python -m json.tool
```

## Understanding NRG Behavior

### Emotional States
As you chat, NRG detects:
- **Critical:** Self-harm indicators → Urgent support
- **Frustrated:** Stuck or angry → Solution-focused
- **High:** Motivated and energized → Match intensity
- **Temptation:** Distracted → Interrupt gently
- **Confused:** Lost → Step-by-step clarity
- **Low:** Sad or tired → Encouragement
- **Neutral:** Calm → Balanced response

Try talking about different things and watch the emotion detection:
```
"I'm so frustrated with this bug"
→ emotion: frustrated, intensity: high

"I'm ready to crush these goals"  
→ emotion: high, intensity: high

"I feel really lost right now"
→ emotion: confused, intensity: medium
```

### Task Planning
NRG generates AI-powered daily plans:
```bash
# View today's tasks
python -c "from analyzer.task_planner import get_todays_plan; import json; print(json.dumps(get_todays_plan(), indent=2))"

# Complete a task
python -c "from analyzer.task_planner import complete_task, grade_day; complete_task(0); print(grade_day())"
```

### Idle Thoughts
NRG thinks autonomously in the background:
```bash
# Check idle thoughts
python -c "from analyzer.consciousness_engine import get_thought_history; import json; print(json.dumps(get_thought_history(), indent=2))"
```

### Neural Graph
Visualize what NRG is learning about your patterns:
```bash
# Get strong associations
python -c "from analyzer.neural_graph import get_strong_patterns; patterns = get_strong_patterns(threshold=2); print(patterns[:10])"
```

## API Examples

### Python Requests
```python
import requests

BASE_URL = "http://127.0.0.1:8000/api"

# Send message
response = requests.post(
    f"{BASE_URL}/chat",
    json={"message": "What should I focus on today?"}
)
print(response.json())

# Get memories
response = requests.get(f"{BASE_URL}/memory")
memories = response.json()["memories"]
print(f"Total memories: {len(memories)}")

# Get today's tasks
response = requests.get(f"{BASE_URL}/tasks/today")
tasks = response.json()["tasks"]["tasks"]
for task in tasks:
    print(f"- {task['title']} ({task['priority']})")

# Get performance grade
response = requests.get(f"{BASE_URL}/tasks/grade")
grade = response.json()["grade"]
print(f"Today's grade: {grade['grade']}")
```

### cURL
```bash
# Send chat message
curl -X POST http://127.0.0.1:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello NRG"}'

# Get memory stats
curl http://127.0.0.1:8000/api/memory/stats

# Search memories
curl "http://127.0.0.1:8000/api/memory/search?query=productivity"

# Get today's tasks
curl http://127.0.0.1:8000/api/tasks/today
```

## Customization

### Update NRG's Personality
```python
from analyzer.consciousness_engine import load_identity, update_identity

# Load current identity
identity = load_identity()

# Customize
update_identity("name", "Your AI Name")
update_identity("persona", "your custom persona description")
update_identity("core_beliefs", [
    "Belief 1",
    "Belief 2",
    "Belief 3"
])
update_identity("current_goals", [
    "Goal 1",
    "Goal 2"
])
```

### Fine-tune Emotion Detection
Edit `analyzer/emotion_engine.py`:
```python
# Add custom emotional signals
signal_map = {
    "custom_emotion": [
        "keyword1", "keyword2", "keyword3"
    ]
}
```

### Adjust Task Planning
Edit `analyzer/task_planner.py`:
```python
# Change task grading scale
if completion_rate >= 0.90:
    grade = "S+"  # Custom tier
```

## Troubleshooting

### API Key Issues
```
Error: "API key not found"
→ Make sure config.json has openrouter_api_key set
→ Or set OPENROUTER_API_KEY environment variable
```

### Memory Not Saving
```
Error: "Memory save error"
→ Check write permissions in analyzer/ folder
→ Ensure memory.json isn't corrupted (try deleting it)
```

### Emotion Detection Not Working
```
→ Check that text matches keywords in emotion_engine.py
→ Try exact phrase: "I'm frustrated"
→ Emotion detection is keyword-based, not AI-based yet
```

### Graph Not Building
```
→ Graph updates only with >1 node extracted
→ Must use keywords from semantic nodes (productivity, focus, etc.)
→ Check graph.json exists after first interaction
```

## Project Structure

```
NRG/
├── analyzer/
│   ├── main.py              # Entry point
│   ├── api_server.py        # FastAPI server
│   ├── consciousness_engine.py
│   ├── emotion_engine.py
│   ├── memory_manager.py
│   ├── neural_graph.py
│   ├── task_planner.py
│   ├── ai_engine/
│   │   ├── gpt_client.py
│   │   └── prompt_builder.py
│   ├── ui/
│   │   ├── index.html
│   │   ├── style.css
│   │   └── script.js
│   ├── memory.json          # Generated: conversation history
│   ├── graph.json           # Generated: semantic graph
│   ├── identity.json        # Generated: NRG personality
│   ├── tasks.json           # Generated: task history
│   └── idle_thoughts.json   # Generated: autonomous thoughts
├── config.json              # Configuration (create from example)
├── requirements.txt         # Python dependencies
├── README.md
├── ARCHITECTURE.md
└── GETTING_STARTED.md       # This file
```

## Next Steps

1. **Run interactive mode:** `python analyzer/main.py`
2. **Have conversations:** Talk about your goals, projects, feelings
3. **Monitor learning:** Check memory.json and graph.json
4. **Try API:** Start api_server and test endpoints
5. **Customize:** Edit identity, add custom emotions, adjust grading
6. **Integrate:** Build your own UI or integrations on top

## Resources

- [OpenRouter Docs](https://openrouter.ai/docs)
- [FastAPI Tutorial](https://fastapi.tiangolo.com/)
- [Vis.js Graph Library](https://visjs.org/)

## Common Questions

**Q: Can NRG access the internet?**
A: Not in this version. Currently limited to local file operations and API calls.

**Q: Does it learn/improve over time?**
A: Yes! Neural graph strengthens associations and memory accumulates context. Not machine learning, but associative learning.

**Q: Can I use a different AI model?**
A: Yes! Change `model` parameter in gpt_client.py or use different OpenRouter models.

**Q: How do I back up my data?**
A: All data is in JSON files in the `analyzer/` folder. Backup memory.json, graph.json, identity.json, tasks.json, idle_thoughts.json.

**Q: Can multiple users use NRG?**
A: Not yet - data is shared. Multi-user would require database migration and authentication.

---

**Questions?** Open an issue on GitHub or check the main README.md for more info.

Happy talking to your personal AI! 🚀
