"""
Debate orchestrator manages the flow of debate between multiple agents.
"""

from typing import List, Dict
from agent import Agent
import time


class DebateOrchestrator:
    """Manages debate flow and agent interactions."""
    
    def __init__(self, topic: str, agents: List[Agent], max_rounds: int = 5):
        """
        Initialize debate orchestrator.
        
        Args:
            topic: The debate topic
            agents: List of participating agents
            max_rounds: Maximum number of debate rounds
        """
        self.topic = topic
        self.agents = agents
        self.max_rounds = max_rounds
        self.current_round = 0
        self.debate_history: List[Dict] = []
        self.is_running = False
        
    def get_debate_context(self) -> str:
        """Get current debate context from history."""
        if not self.debate_history:
            return "This is the beginning of the debate."
        
        context_parts = []
        for entry in self.debate_history[-6:]:  # Last 6 messages
            context_parts.append(f"{entry['agent']}: {entry['message']}")
        
        return "\n".join(context_parts)
    
    def get_recent_messages(self, exclude_agent: Agent) -> List[str]:
        """Get recent messages excluding a specific agent."""
        messages = []
        for entry in self.debate_history[-5:]:
            if entry['agent'] != exclude_agent.name:
                messages.append(f"{entry['agent']}: {entry['message']}")
        return messages
    
    def conduct_round(self, callback=None) -> Dict:
        """
        Conduct one round of debate.
        
        Args:
            callback: Optional callback function to update GUI during debate
            
        Returns:
            Dictionary with round results
        """
        if self.current_round >= self.max_rounds:
            return {"status": "completed", "message": "Debate has reached maximum rounds."}
        
        self.current_round += 1
        round_messages = []
        
        # Each agent speaks in this round
        for agent in self.agents:
            if callback:
                callback(f"🤔 {agent.name} is thinking...")
            
            # Get debate context and recent messages
            context = self.get_debate_context()
            recent_messages = self.get_recent_messages(agent)
            
            # Generate response
            response = agent.generate_response(
                topic=self.topic,
                debate_context=context,
                other_agents_messages=recent_messages
            )
            
            # Store in history
            entry = {
                "round": self.current_round,
                "agent": agent.name,
                "message": response
            }
            self.debate_history.append(entry)
            round_messages.append(entry)
            
            if callback:
                callback(f"💬 {agent.name} says: {response}")
        
        return {
            "status": "success",
            "round": self.current_round,
            "messages": round_messages
        }
    
    def reset(self):
        """Reset debate to initial state."""
        self.current_round = 0
        self.debate_history = []
        for agent in self.agents:
            agent.conversation_history = []
    
    def get_statistics(self) -> Dict:
        """Get debate statistics."""
        agent_stats = {}
        for agent in self.agents:
            agent_stats[agent.name] = {
                "messages": sum(1 for entry in self.debate_history if entry['agent'] == agent.name),
                "personality": agent.personality,
                "position": agent.position
            }
        return {
            "rounds": self.current_round,
            "total_messages": len(self.debate_history),
            "agents": agent_stats
        }

