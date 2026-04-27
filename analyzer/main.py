"""
NRG Main Entry Point
Central orchestration of all NRG subsystems.
"""

import json
import threading
import time
from ai_engine.prompt_builder import build_prompt, build_system_prompt
from ai_engine.gpt_client import get_ai_response
from consciousness_engine import (
    get_inner_monologue,
    idle_thought_loop,
    load_identity
)
from emotion_engine import detect_emotion, classify_response_strategy
from memory_manager import save_memory, load_memory, get_recent_memory
from neural_graph import update_graph, get_strong_patterns
from task_planner import get_todays_plan

# Global state
activated = False
consciousness_thread = None


def initialize_nrg():
    """Initialize NRG systems."""
    global consciousness_thread
    
    print("🚀 NRG Conscious OS Initializing...")
    
    # Start consciousness background thread
    consciousness_thread = threading.Thread(
        target=idle_thought_loop,
        daemon=True
    )
    consciousness_thread.start()
    
    print("✅ NRG ready for interaction")


def process_user_input(user_input):
    """
    Process user input through full NRG pipeline.
    
    1. Detect emotion
    2. Get inner monologue
    3. Build contextual prompt
    4. Generate response
    5. Save to memory
    6. Update neural graph
    """
    
    print(f"\n👤 User: {user_input}")
    
    # Step 1: Detect emotion
    emotion_result = detect_emotion(user_input)
    print(f"🔥 Emotion detected: {emotion_result['emotion']} ({emotion_result['intensity']})")
    
    # Step 2: Inner monologue
    inner_thought = get_inner_monologue(user_input)
    print(f"💭 Inner thought: {inner_thought}")
    
    # Step 3: Build contextual prompt
    recent_memory = get_recent_memory(limit=3)
    identity = load_identity()
    
    prompt = build_prompt(
        user_input,
        identity=identity,
        current_emotion=emotion_result,
        recent_memory=recent_memory,
        context="conversation"
    )
    
    # Step 4: Generate AI response
    try:
        ai_response = get_ai_response(prompt, temperature=0.8)
    except Exception as e:
        print(f"❌ Error generating response: {e}")
        ai_response = "I encountered an error processing your request."
    
    print(f"\n🤖 NRG: {ai_response}\n")
    
    # Step 5: Save to memory
    save_memory(
        user_input=user_input,
        ai_response=ai_response,
        domain=emotion_result.get("intent"),
        intent=emotion_result.get("intent"),
        emotion=emotion_result.get("emotion")
    )
    
    # Step 6: Update neural graph
    nodes = extract_semantic_nodes(user_input)
    if len(nodes) > 1:
        update_graph(nodes, description=user_input[:50])
    
    return {
        "response": ai_response,
        "emotion": emotion_result,
        "inner_thought": inner_thought
    }


def extract_semantic_nodes(text):
    """
    Extract key semantic nodes from text for graph update.
    Simple keyword extraction (can be enhanced with NLP).
    """
    keywords = [
        "productivity", "focus", "task", "goal", "work",
        "motivation", "schedule", "deadline", "project",
        "learning", "habit", "discipline", "rest"
    ]
    
    text_lower = text.lower()
    nodes = []
    
    for keyword in keywords:
        if keyword in text_lower:
            nodes.append(keyword)
    
    # If no keywords found, use first few words as nodes
    if not nodes:
        words = text.split()[:3]
        nodes = [w.lower().strip(".,!?") for w in words if len(w) > 3]
    
    return nodes


def get_daily_briefing():
    """
    Get morning briefing with tasks and emotional context.
    """
    print("\n📋 === DAILY BRIEFING ===\n")
    
    # Get today's task plan
    plan = get_todays_plan()
    print(f"Focus Area: {plan.get('focus_area', 'General productivity')}\n")
    print("Today's Tasks:")
    
    for i, task in enumerate(plan.get("tasks", []), 1):
        priority = task.get("priority", "medium").upper()
        duration = task.get("estimated_duration", "unknown")
        print(f"  {i}. [{priority}] {task.get('title')} ({duration})")
    
    # Get strong patterns (insights)
    patterns = get_strong_patterns(threshold=3)
    if patterns:
        print("\n🔗 Strong Patterns Detected:")
        for node1, node2, weight in patterns[:3]:
            print(f"  - {node1} ↔ {node2} (strength: {weight})")
    
    print("\n" + "="*40 + "\n")


def start_interactive_mode():
    """Start interactive chat with NRG."""
    
    initialize_nrg()
    get_daily_briefing()
    
    print("🎤 NRG Interactive Mode (type 'exit' to quit)\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if user_input.lower() in ["exit", "quit", "bye"]:
                print("\n👋 NRG: See you later!")
                break
            
            if not user_input:
                continue
            
            result = process_user_input(user_input)
            
        except KeyboardInterrupt:
            print("\n\n👋 NRG: Interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")


if __name__ == "__main__":
    start_interactive_mode()
