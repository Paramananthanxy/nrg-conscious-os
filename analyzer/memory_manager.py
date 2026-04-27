"""
Memory Manager
Persistent storage and retrieval of conversation history and structured data.
"""

import json
import os
import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MEMORY_FILE = os.path.join(BASE_DIR, "memory.json")


def load_memory():
    """Load all saved memories (conversation history)."""
    if not os.path.exists(MEMORY_FILE):
        return []
    
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)
    except Exception as e:
        print(f"⚠️ Memory load error: {e}")
        return []


def save_memory(user_input, ai_response=None, domain=None, intent=None, emotion=None):
    """
    Save a memory entry.
    
    Supports two formats:
    1. Simple: save_memory(user_text, response_text)
    2. Structured: save_memory({...dict...})
    """
    
    memory = load_memory()
    
    # Handle dict input (structured mode)
    if isinstance(user_input, dict):
        entry = user_input
    else:
        # Build structured entry
        entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "user": user_input,
            "nrg": ai_response,
            "domain": domain,
            "intent": intent,
            "emotion": emotion
        }
    
    memory.append(entry)
    
    # Save to file
    try:
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            json.dump(memory, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"⚠️ Memory save error: {e}")


def get_recent_memory(limit=5):
    """Get last N memory entries."""
    memory = load_memory()
    return memory[-limit:] if memory else []


def search_memory(query):
    """Search memory for entries matching query."""
    memory = load_memory()
    results = []
    
    query_lower = query.lower()
    
    for entry in memory:
        user_text = entry.get("user", "").lower()
        response_text = entry.get("nrg", "").lower()
        
        if query_lower in user_text or query_lower in response_text:
            results.append(entry)
    
    return results


def get_memory_by_domain(domain):
    """Get all memories associated with a specific domain."""
    memory = load_memory()
    return [m for m in memory if m.get("domain") == domain]


def get_memory_by_emotion(emotion):
    """Get all memories from a specific emotional state."""
    memory = load_memory()
    return [m for m in memory if m.get("emotion") == emotion]


def clear_old_memory(days=90):
    """Delete memories older than N days."""
    memory = load_memory()
    cutoff = datetime.datetime.now() - datetime.timedelta(days=days)
    
    filtered = []
    for entry in memory:
        try:
            timestamp = datetime.datetime.fromisoformat(entry.get("timestamp", ""))
            if timestamp > cutoff:
                filtered.append(entry)
        except:
            # Keep entries without valid timestamp
            filtered.append(entry)
    
    try:
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            json.dump(filtered, f, indent=2, ensure_ascii=False)
        print(f"✅ Cleared {len(memory) - len(filtered)} old memories")
    except Exception as e:
        print(f"⚠️ Error clearing memory: {e}")


def export_memory(filename="memory_export.json"):
    """Export all memories to a file for backup."""
    memory = load_memory()
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(memory, f, indent=2, ensure_ascii=False)
        print(f"✅ Memory exported to {filename}")
    except Exception as e:
        print(f"⚠️ Export error: {e}")


def get_memory_stats():
    """Get statistics about stored memories."""
    memory = load_memory()
    
    total = len(memory)
    domains = {}
    emotions = {}
    
    for entry in memory:
        domain = entry.get("domain", "none")
        emotion = entry.get("emotion", "none")
        
        domains[domain] = domains.get(domain, 0) + 1
        emotions[emotion] = emotions.get(emotion, 0) + 1
    
    return {
        "total_entries": total,
        "domains": domains,
        "emotions": emotions,
        "oldest": memory[0].get("timestamp") if memory else None,
        "newest": memory[-1].get("timestamp") if memory else None
    }
