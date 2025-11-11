"""
Simple example demonstrating multi-agent debate without GUI.
This is useful for understanding how the agents interact programmatically.
"""

from agent import Agent
from debate_orchestrator import DebateOrchestrator


def simple_debate_example():
    """Run a simple debate example."""
    
    print("=" * 80)
    print("Multi-Agent Debate Example")
    print("=" * 80)
    print()
    
    # Create agents with different personalities and positions
    topic = "Should AI development be regulated?"
    
    agent1 = Agent(
        name="Alice",
        personality="Logical and analytical, uses data and facts",
        position="Pro-regulation: AI needs oversight to prevent harm",
        model="llama3.2"  # Change this to your preferred Ollama model
    )
    
    agent2 = Agent(
        name="Bob",
        personality="Passionate and persuasive, focuses on innovation",
        position="Anti-regulation: Regulation stifles innovation",
        model="llama3.2"
    )
    
    agent3 = Agent(
        name="Charlie",
        personality="Balanced and diplomatic, seeks middle ground",
        position="Moderate regulation: Some oversight but not too restrictive",
        model="llama3.2"
    )
    
    # Create orchestrator
    orchestrator = DebateOrchestrator(
        topic=topic,
        agents=[agent1, agent2, agent3],
        max_rounds=3  # 3 rounds for this example
    )
    
    print(f"Topic: {topic}")
    print(f"Participants: {', '.join([a.name for a in orchestrator.agents])}")
    print()
    print("=" * 80)
    print()
    
    # Run debate rounds
    for round_num in range(orchestrator.max_rounds):
        print(f"\n{'='*80}")
        print(f"ROUND {round_num + 1}")
        print(f"{'='*80}\n")
        
        result = orchestrator.conduct_round()
        
        if result["status"] == "completed":
            print("Debate completed!")
            break
        
        # Display messages from this round
        for msg in result["messages"]:
            print(f"{msg['agent']}:")
            print(f"  {msg['message']}")
            print()
        
        # Small delay between rounds
        import time
        time.sleep(1)
    
    # Show statistics
    print("\n" + "=" * 80)
    print("DEBATE STATISTICS")
    print("=" * 80)
    stats = orchestrator.get_statistics()
    print(f"Total Rounds: {stats['rounds']}")
    print(f"Total Messages: {stats['total_messages']}")
    print("\nAgent Statistics:")
    for agent_name, agent_stats in stats['agents'].items():
        print(f"  {agent_name}:")
        print(f"    Messages: {agent_stats['messages']}")
        print(f"    Personality: {agent_stats['personality']}")
        print(f"    Position: {agent_stats['position']}")


if __name__ == "__main__":
    print("Make sure Ollama is running on localhost:11434")
    print("Press Enter to start the debate...")
    input()
    
    try:
        simple_debate_example()
    except KeyboardInterrupt:
        print("\n\nDebate interrupted by user.")
    except Exception as e:
        print(f"\n\nError: {e}")
        print("Make sure Ollama is running and the model is available.")

