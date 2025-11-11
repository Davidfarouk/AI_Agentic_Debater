# Multi-Agent Debate System

A Python application that creates two AI agents that debate with each other in real-time, with a beautiful graphical user interface to visualize their interactions. One agent supports your argument, while the other opposes it.

## Features

- 🤖 **Two AI Agents**: Automatically creates a Supporter (FOR) and Opponent (AGAINST) agent
- 💬 **Real-time Debates**: Watch agents interact and respond to each other's arguments
- 🎨 **Modern GUI Interface**: Clean, dark-themed interface built with tkinter
- 🦙 **Ollama Integration**: Uses local Ollama models (no API keys needed!)
- 🎯 **Simple & Intuitive**: Just enter your argument and watch the debate unfold
- 🔄 **Auto-Detection**: Automatically detects available Ollama models

## Screenshots

The interface features:
- Color-coded messages (Supporter in blue, Opponent in red)
- Real-time thinking indicators
- Dark theme for comfortable viewing
- Round-by-round debate progression

## Prerequisites

1. **Python 3.7+** installed on your system
2. **Ollama** installed and running locally
   - Download from: https://ollama.ai
   - Make sure Ollama is running: `ollama serve`
   - Pull a model: `ollama pull llama3.1:8b` (or any other model)

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/multi-agent-debate.git
   cd multi-agent-debate
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Linux/Mac:
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Start Ollama** (if not already running):
   ```bash
   ollama serve
   ```

2. **Pull a model** (if you haven't already):
   ```bash
   ollama pull llama3.1:8b
   ```
   Or use any other model like: `mistral`, `deepseek-r1`, `gpt-oss`, etc.

3. **Run the application**:
   ```bash
   python main.py
   ```
   Or on Windows, double-click `run_debate.bat`

4. **Start a debate**:
   - Enter your argument in the text box (e.g., "AI development should be regulated")
   - Select an Ollama model from the dropdown
   - Set the number of rounds (default: 5)
   - Click "▶ Start Debate"
   - Watch the two agents debate your argument!

## How It Works

1. **Agent Class** (`agent.py`):
   - Each agent has a unique personality and position
   - Agents use Ollama API to generate responses
   - Agents maintain conversation history and context

2. **Debate Orchestrator** (`debate_orchestrator.py`):
   - Manages the flow of debate rounds
   - Provides context to each agent about the current debate state
   - Tracks debate history and statistics

3. **GUI Interface** (`gui.py`):
   - Simplified interface focused on the debate experience
   - Auto-detects available Ollama models
   - Real-time display of agent interactions
   - Color-coded messages for easy following

## Project Structure

```
multi-agent-debate/
├── agent.py                 # Agent class with Ollama integration
├── debate_orchestrator.py   # Manages debate flow and rounds
├── gui.py                   # Main GUI application
├── main.py                  # Entry point
├── check_ollama.py          # Utility to check available models
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Example Arguments to Try

- "AI development should be regulated to prevent potential harm"
- "Remote work is more productive than office work"
- "Social media platforms should be held responsible for content"
- "Space exploration is worth the cost"
- "College education should be free"

## Customization

### Changing Models
The application automatically detects your available Ollama models. You can:
- Pull new models: `ollama pull <model-name>`
- Click "🔄 Refresh Models" in the GUI
- Select any model from the dropdown

### Adjusting Agent Behavior
Modify the system prompt in `agent.py`'s `get_system_prompt()` method to change how agents behave, their response style, or length.

### Adding More Rounds
Simply increase the "Number of Rounds" in the GUI (up to 20 rounds).

## Troubleshooting

**"Could not connect to Ollama" error**:
- Make sure Ollama is running: `ollama serve`
- Check that Ollama is accessible at `http://localhost:11434`
- Verify Ollama is installed correctly

**Model not found**:
- Pull the model first: `ollama pull <model-name>`
- Click "🔄 Refresh Models" button in the GUI
- Check available models: `ollama list`

**Slow responses**:
- Use a smaller/faster model (e.g., `llama3.1:8b` instead of larger models)
- Reduce the number of rounds
- Check your system resources (CPU/RAM)

**GUI window not appearing**:
- Make sure tkinter is installed: `python -m tkinter` (should open a test window)
- Try running from command line to see error messages
- On Linux, you may need: `sudo apt-get install python3-tk`

## Learning Points

This project demonstrates:
- **Multi-agent systems**: How multiple AI agents can interact and debate
- **Ollama integration**: Using local LLMs via REST API
- **GUI development**: Building interactive interfaces with tkinter
- **Threading**: Running long operations without freezing the UI
- **Agent design**: Creating agents with distinct personalities and behaviors
- **Real-time updates**: Displaying agent thinking and responses in real-time

## Contributing

Feel free to fork this project and submit pull requests! Some ideas for contributions:
- Add export functionality (save debates to file)
- Implement voting/scoring system
- Add more agent personalities
- Create different debate formats
- Add agent memory across multiple debates

## License

This is an educational project. Feel free to modify and experiment!

## Acknowledgments

- Built with [Ollama](https://ollama.ai) for local LLM inference
- Uses Python's tkinter for the GUI
- Inspired by multi-agent AI systems research

Enjoy your debates! 🎉
