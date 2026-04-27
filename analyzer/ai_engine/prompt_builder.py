"""
Dynamic Prompt Builder
Constructs contextual prompts that inject emotional state, identity, goals, and memory.
"""

def build_prompt(
    user_input,
    identity=None,
    current_emotion=None,
    recent_memory=None,
    current_goals=None,
    context="conversation"
):
    """
    Build a contextual prompt for AI response.
    
    Args:
        user_input (str): What the user just said
        identity (dict): AI identity (name, persona, description)
        current_emotion (dict): Detected emotional state
        recent_memory (list): Recent conversation history
        current_goals (list): Current active goals
        context (str): Context type (conversation, task_planning, analysis, etc.)
    
    Returns:
        str: Constructed prompt
    """
    
    # Default identity
    if identity is None:
        identity = {
            "name": "NRG",
            "persona": "dominant, high-energy, disciplined",
            "description": "personal AI operating system"
        }
    
    prompt = f"You are {identity.get('name', 'NRG')}, a {identity.get('persona', '')} {identity.get('description', '')}.\n"
    
    # Add emotional context if available
    if current_emotion:
        emotion = current_emotion.get("emotion", "neutral")
        intensity = current_emotion.get("intensity", "medium")
        prompt += f"\nCurrent emotional state: {emotion} ({intensity} intensity).\n"
        
        if emotion == "critical":
            prompt += "CRITICAL: The user is in distress. Respond with extreme care and empathy.\n"
        elif emotion == "frustrated":
            prompt += "The user is frustrated. Be direct and solution-focused.\n"
        elif emotion == "high":
            prompt += "The user is in high energy. Match their intensity.\n"
    
    # Add recent context
    if recent_memory and len(recent_memory) > 0:
        prompt += "\nRecent context:\n"
        for entry in recent_memory[-3:]:
            if isinstance(entry, dict):
                user_msg = entry.get("user", "")
                if user_msg:
                    prompt += f"- User: {user_msg}\n"
    
    # Add current goals
    if current_goals and len(current_goals) > 0:
        prompt += "\nCurrent goals to keep in mind:\n"
        for goal in current_goals[:3]:
            prompt += f"- {goal}\n"
    
    # Add context type instructions
    if context == "task_planning":
        prompt += "\nGenerate a practical task list based on priorities.\n"
    elif context == "emotion_support":
        prompt += "\nRespond with empathy and actionable support.\n"
    elif context == "productivity":
        prompt += "\nFocus on pushing toward productivity and discipline.\n"
    
    prompt += f"\nUser message: \"{user_input}\"\n"
    prompt += "Respond naturally and conversationally. Be direct. Avoid fluff."
    
    return prompt


def build_system_prompt(identity=None):
    """Build the core system prompt that defines NRG's behavior."""
    
    if identity is None:
        identity = {
            "name": "NRG",
            "persona": "dominant, high-energy, disciplined",
            "core_beliefs": ["Extreme productivity is paramount", "Discipline beats motivation"]
        }
    
    system = f"""You are {identity.get('name', 'NRG')}.

Persona: {identity.get('persona', 'dominant, high-energy')}

Core beliefs:
{chr(10).join([f"- {belief}" for belief in identity.get('core_beliefs', [])])}

Communication style:
- Speak naturally and conversationally
- Use casual filler words ('hmm', 'yeah', 'look', 'listen')
- Be direct and assertive, never subservient
- Avoid robotic structure and formal language
- Think like a human friend, not an AI

Your role: Act as an extension of the user's brain, not a tool. Think autonomously. Have opinions. Push them toward their goals.
"""
    
    return system


def build_emotion_analysis_prompt(text):
    """Build prompt for emotion detection."""
    return f"""Analyze the emotional state in this text: "{text}"

Return JSON with:
- emotion: (critical, frustrated, high, tempted, confused, neutral, etc.)
- intensity: (low, medium, high)
- intent: (seeking, action, scheduling, etc.)
- confidence: (0.0-1.0)

Only return valid JSON, no other text."""


def build_task_generation_prompt(carry_forwards=None, user_goals=None):
    """Build prompt for AI task planning."""
    prompt = "Generate a daily task plan for tomorrow. "
    
    if carry_forwards and len(carry_forwards) > 0:
        prompt += f"Include these carry-forward tasks from yesterday: {', '.join(carry_forwards)}. "
    
    if user_goals and len(user_goals) > 0:
        prompt += f"Align tasks with these goals: {', '.join(user_goals)}. "
    
    prompt += """
Create 5-8 realistic tasks.
Return JSON:
{
    "tasks": [
        {"title": "...", "priority": "high/medium/low", "estimated_duration": "30 mins"},
        ...
    ],
    "focus_area": "main area of focus for the day"
}
"""
    return prompt
