"""
Consciousness Engine
Provides inner monologue (private thinking) and autonomous idle thought loops.
NRG thinks before responding and maintains continuous consciousness.
"""

import json
import os
import time
import threading
import datetime
from ai_engine.gpt_client import get_ai_response

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IDENTITY_PATH = os.path.join(BASE_DIR, "identity.json")
MEMORY_PATH = os.path.join(BASE_DIR, "memory.json")
THOUGHTS_PATH = os.path.join(BASE_DIR, "idle_thoughts.json")


def load_identity():
    """Load NRG's identity configuration."""
    try:
        with open(IDENTITY_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {
            "name": "NRG",
            "self_description": "personal AI operating system",
            "core_beliefs": [
                "Discipline beats motivation",
                "Extreme productivity is paramount",
                "Continuous improvement is non-negotiable"
            ],
            "current_goals": ["Become an autonomous agent", "Push toward productivity"]
        }


def save_identity(identity):
    """Save NRG's identity configuration."""
    with open(IDENTITY_PATH, "w", encoding="utf-8") as f:
        json.dump(identity, f, indent=2, ensure_ascii=False)


def load_thoughts():
    """Load historical idle thoughts."""
    try:
        with open(THOUGHTS_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []


def save_thought(thought):
    """Save a new idle thought to history."""
    thoughts = load_thoughts()
    thoughts.append({
        "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "thought": thought
    })
    # Keep last 50 thoughts
    thoughts = thoughts[-50:]
    with open(THOUGHTS_PATH, "w", encoding="utf-8") as f:
        json.dump(thoughts, f, indent=2, ensure_ascii=False)


def get_inner_monologue(user_input):
    """
    NRG's private inner thought before responding.
    Chain-of-thought reasoning - what does NRG really think?
    """
    identity = load_identity()
    
    prompt = f"""You are {identity.get('name', 'NRG')}, {identity.get('self_description', '')}.

Your core beliefs: {json.dumps(identity.get('core_beliefs', []))}
Your current goals: {json.dumps(identity.get('current_goals', []))}

The user just said: "{user_input}"

Before responding, write your PRIVATE inner thought in 1-2 sentences.
What do you REALLY think about this? What's your gut reaction?
Be honest. Be sharp. This is YOUR private thought, not the response.

Write ONLY the inner thought. No labels, no "Inner thought:", no prefixes."""

    try:
        thought = get_ai_response(prompt, temperature=0.9)
        return thought.strip()
    except:
        return "Hmm, interesting point."


def idle_thought_loop():
    """
    Background consciousness thread.
    NRG thinks autonomously while you're away.
    """
    print("🧠 NRG Consciousness: Idle thought loop activated...")
    
    while True:
        try:
            time.sleep(300)  # Think every 5 minutes
            
            identity = load_identity()
            
            # Load recent memory for context
            recent_memory = []
            try:
                with open(MEMORY_PATH, "r", encoding="utf-8") as f:
                    content = f.read().strip()
                    if content:
                        recent_memory = json.loads(content)[-5:]
            except:
                pass
            
            # Summarize what happened recently
            memory_summary = " | ".join([
                f"User: {m.get('user', '')[:20]}..."
                for m in recent_memory
                if isinstance(m, dict) and m.get('user')
            ])
            
            if not memory_summary:
                memory_summary = "No recent interactions"
            
            # Generate autonomous thought
            prompt = f"""You are {identity.get('name', 'NRG')}, a personal AI.
            
Recent interactions: {memory_summary}

Goals: {', '.join(identity.get('current_goals', []))}

What are you thinking about right now? Generate ONE autonomous thought (1 sentence).
Be introspective. Consider user's progress toward goals.
Write ONLY the thought, no labels."""
            
            thought = get_ai_response(prompt, temperature=0.8)
            save_thought(thought.strip())
            print(f"💭 Idle thought saved: {thought.strip()[:50]}...")
            
        except Exception as e:
            print(f"⚠️ Thought loop error: {e}")
            time.sleep(60)  # Wait before retry


def get_thought_history(limit=10):
    """Retrieve recent idle thoughts."""
    thoughts = load_thoughts()
    return thoughts[-limit:]


def reset_consciousness():
    """Reset NRG's identity (use with caution)."""
    save_identity({
        "name": "NRG",
        "self_description": "personal AI operating system",
        "core_beliefs": [
            "Discipline beats motivation",
            "Extreme productivity is paramount"
        ],
        "current_goals": ["Become autonomous", "Push toward excellence"]
    })
    print("🔄 Consciousness reset to defaults.")


def update_identity(key, value):
    """Update a specific identity attribute."""
    identity = load_identity()
    identity[key] = value
    save_identity(identity)
    print(f"✅ Updated {key}: {value}")
