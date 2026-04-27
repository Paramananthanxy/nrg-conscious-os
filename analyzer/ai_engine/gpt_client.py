"""
OpenRouter AI Client
Provides interface to OpenRouter API for model-agnostic AI responses.
Automatically selects best available model based on pricing and availability.
"""
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY", "sk-or-v1-YOUR_API_KEY_HERE")

def get_ai_response(prompt, model="openrouter/auto", temperature=0.7):
    """
    Get AI response from OpenRouter API.
    
    Args:
        prompt (str): The user prompt/message
        model (str): Model to use (openrouter/auto for best available)
        temperature (float): Creativity level (0.0-1.0)
    
    Returns:
        str: AI response text
    """
    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
                "HTTP-Referer": "http://localhost",
                "X-Title": "NRG Assistant"
            },
            json={
                "model": model,
                "temperature": temperature,
                "messages": [
                    {
                        "role": "system",
                        "content": "You are NRG, a highly expressive, dominant intelligence. Speak naturally and casually. Avoid robotic structure."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            }
        )

        data = response.json()

        if "choices" not in data:
            error_msg = data.get("error", {}).get("message", "Unknown error")
            print(f"❌ API Error: {error_msg}")
            return f"AI response error: {error_msg}"

        return data["choices"][0]["message"]["content"]

    except Exception as e:
        print(f"❌ Request failed: {str(e)}")
        return "Unable to generate response at this time."


def get_ai_response_streaming(prompt, model="openrouter/auto", temperature=0.7):
    """
    Get AI response with streaming support for real-time output.
    
    Args:
        prompt (str): The user prompt
        model (str): Model to use
        temperature (float): Creativity level
        
    Yields:
        str: Chunks of response text
    """
    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
                "HTTP-Referer": "http://localhost",
                "X-Title": "NRG Assistant"
            },
            json={
                "model": model,
                "temperature": temperature,
                "stream": True,
                "messages": [
                    {
                        "role": "system",
                        "content": "You are NRG, a highly expressive, dominant intelligence. Speak naturally and casually."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            },
            stream=True
        )

        for line in response.iter_lines():
            if line:
                line = line.decode("utf-8")
                if line.startswith("data: "):
                    data = line[6:]
                    if data != "[DONE]":
                        try:
                            chunk = requests.models.complexjson.loads(data)
                            if "choices" in chunk:
                                delta = chunk["choices"][0].get("delta", {})
                                if "content" in delta:
                                    yield delta["content"]
                        except:
                            pass

    except Exception as e:
        print(f"❌ Streaming failed: {str(e)}")
        yield "Unable to stream response."
