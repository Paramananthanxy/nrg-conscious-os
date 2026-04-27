"""
Emotion Detection Engine
Real-time emotional state classification and intent recognition.
Uses signal matching with negation awareness.
"""


def detect_emotion(text):
    """
    Detect emotional state from text input.
    
    Returns dict with:
    - emotion: classified emotional state
    - intent: user's intent
    - intensity: high/medium/low
    - confidence: 0.0-1.0
    """
    
    text = text.lower()
    
    # Negation words that reverse emotional signals
    NEGATIONS = ["not", "no", "dont", "don't", "never", "isn't", "aren't", "wasn't", "weren't"]
    
    def has_negation(signal):
        """Check if signal is preceded by negation."""
        for neg in NEGATIONS:
            if f"{neg} {signal}" in text or f"{neg} {signal}" in text:
                return True
        return False
    
    # ⚠️ CRITICAL SIGNALS - Always prioritize
    critical_signals = [
        "suicide", "kill myself", "end my life",
        "don't want to live", "want to die",
        "i give up", "no reason to live"
    ]
    
    for signal in critical_signals:
        if signal in text and not has_negation(signal):
            return {
                "emotion": "critical",
                "intent": "self_harm",
                "intensity": "high",
                "confidence": 0.95
            }
    
    # Signal map for emotional classification
    signal_map = {
        "low": [
            "sad", "empty", "tired", "exhausted", "burnt out",
            "lonely", "depressed", "no energy", "feeling down",
            "nothing matters", "useless", "lost interest", "unmotivated"
        ],
        "frustrated": [
            "frustrated", "angry", "irritated", "annoyed",
            "stuck", "fed up", "hate this", "doesn't work",
            "broken", "struggling"
        ],
        "high": [
            "motivated", "focused", "ready", "disciplined",
            "excited", "confident", "let's go", "i'm ready",
            "pumped", "energized", "fired up"
        ],
        "temptation": [
            "distracted", "scrolling", "wasting time",
            "procrastinating", "can't focus", "addicted",
            "urge", "tempted", "bored"
        ],
        "confused": [
            "confused", "lost", "don't understand",
            "what to do", "unclear", "doubt", "not sure",
            "bewildered"
        ],
        "avoidance": [
            "don't want", "not today",
            "later", "skip", "nope", "can't be bothered"
        ]
    }
    
    # Score each emotion
    scores = {k: 0 for k in signal_map}
    
    for emotion, signals in signal_map.items():
        for signal in signals:
            if signal in text and not has_negation(signal):
                scores[emotion] += 1
    
    # Find best match
    best_emotion = max(scores, key=scores.get)
    score = scores[best_emotion]
    
    # No significant match
    if score == 0:
        return {
            "emotion": "neutral",
            "intent": "seeking",
            "intensity": "low",
            "confidence": 0.5
        }
    
    # Determine intensity
    if score >= 3:
        intensity = "high"
        confidence = 0.85
    elif score >= 2:
        intensity = "medium"
        confidence = 0.7
    else:
        intensity = "low"
        confidence = 0.6
    
    # Infer intent from text patterns
    intent = infer_intent(text)
    
    return {
        "emotion": best_emotion,
        "intent": intent,
        "intensity": intensity,
        "confidence": confidence
    }


def infer_intent(text):
    """Infer user's intent from message."""
    
    text = text.lower()
    
    intent_patterns = {
        "action": [
            "open", "search", "find", "look up", "check", "show",
            "do it", "make", "create", "send", "reply", "delete"
        ],
        "scheduling": [
            "remind", "schedule", "calendar", "tomorrow", "next week",
            "set a reminder", "when", "time"
        ],
        "seeking": [
            "why", "how", "what", "tell me", "explain",
            "can you", "could you", "help"
        ],
        "inquiry": [
            "question", "ask", "curious", "interested",
            "wondering", "what is"
        ],
        "productivity": [
            "task", "project", "goal", "deadline", "work",
            "focus", "productive", "accomplish"
        ]
    }
    
    for intent, patterns in intent_patterns.items():
        if any(pattern in text for pattern in patterns):
            return intent
    
    return "seeking"


def classify_response_strategy(emotion_result):
    """
    Determine the best response strategy based on emotion.
    
    Returns a strategy type: supportive, motivational, analytical, etc.
    """
    
    emotion = emotion_result.get("emotion", "neutral")
    
    strategies = {
        "critical": "URGENT: Provide immediate emotional support and resources",
        "frustrated": "Direct and solution-focused. Acknowledge frustration, move to action.",
        "high": "Match intensity. Push toward goals. Be assertive.",
        "temptation": "Interrupt and redirect. Be direct about distraction.",
        "confused": "Clarify step-by-step. Use structure.",
        "low": "Gentle encouragement. Build small wins.",
        "neutral": "Balanced, informative, friendly."
    }
    
    return strategies.get(emotion, "neutral")
