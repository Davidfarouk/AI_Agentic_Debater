"""
Agent class for multi-agent debate system.
Each agent has a personality, position, and can interact with Ollama LLM.
"""

import requests
import json
from typing import List, Dict, Optional


class Agent:
    """Represents a debate agent with a unique personality and position."""
    
    def __init__(self, name: str, personality: str, position: str, model: str = "llama3.1:8b"):
        """
        Initialize an agent.
        
        Args:
            name: Agent's name
            personality: Agent's personality traits
            position: Agent's position on the debate topic
            model: Ollama model to use (default: llama3.2)
        """
        self.name = name
        self.personality = personality
        self.position = position
        self.model = model
        self.conversation_history: List[Dict[str, str]] = []
        self.ollama_url = "http://localhost:11434/api/generate"
        
    def get_system_prompt(self, topic: str) -> str:
        """Generate system prompt for the agent."""
        return f"""You are {self.name}, a debate participant with the following characteristics:
- Personality: {self.personality}
- Position: {self.position} on the topic: "{topic}"

You are participating in a debate. Your goal is to:
1. Defend your position strongly
2. Respond to other participants' arguments
3. Use your personality traits in your responses
4. Keep responses concise (2-3 sentences)
5. Be respectful but firm in your arguments

Remember: You are {self.name} with {self.personality} personality, arguing for: {self.position}"""
    
    def generate_response(self, topic: str, debate_context: str, other_agents_messages: List[str], show_thinking: bool = False) -> str:
        """
        Generate a response using Ollama.
        
        Args:
            topic: The debate topic
            debate_context: Current state of the debate
            other_agents_messages: Recent messages from other agents
            show_thinking: Whether to show thinking process (for future use)
            
        Returns:
            Agent's response as a string
        """
        # Build the prompt
        system_prompt = self.get_system_prompt(topic)
        
        context_text = ""
        if other_agents_messages:
            context_text = "\n\nRecent arguments from other participants:\n"
            for msg in other_agents_messages[-3:]:  # Last 3 messages
                context_text += f"- {msg}\n"
        
        user_prompt = f"""Debate Topic: {topic}

Current Debate Context:
{debate_context}

{context_text}

Now it's your turn to speak. Respond to the arguments above and defend your position. Keep it concise (2-3 sentences)."""
        
        # Prepare the request
        payload = {
            "model": self.model,
            "prompt": f"{system_prompt}\n\n{user_prompt}",
            "stream": False,
            "options": {
                "temperature": 0.8,
                "top_p": 0.9
            }
        }
        
        try:
            response = requests.post(self.ollama_url, json=payload, timeout=30)
            response.raise_for_status()
            result = response.json()
            
            agent_response = result.get("response", "I have no response at this time.")
            
            # Store in conversation history
            self.conversation_history.append({
                "role": "assistant",
                "content": agent_response
            })
            
            return agent_response.strip()
            
        except requests.exceptions.RequestException as e:
            return f"[Error: Could not connect to Ollama. Make sure Ollama is running on localhost:11434]"
        except Exception as e:
            return f"[Error generating response: {str(e)}]"
    
    def get_formatted_message(self, message: str) -> str:
        """Format message with agent name."""
        return f"{self.name}: {message}"

