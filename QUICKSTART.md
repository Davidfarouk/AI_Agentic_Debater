# Quick Start Guide

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Start Ollama

Make sure Ollama is running:
```bash
ollama serve
```

In another terminal, verify it's working:
```bash
ollama list
```

If you don't have any models, pull one:
```bash
ollama pull llama3.2
```

## Step 3: Run the Application

### Option A: GUI Version (Recommended)
```bash
python main.py
```

### Option B: Simple Example (Command Line)
```bash
python example_simple.py
```

## Step 4: Configure and Start

1. **In the GUI:**
   - Enter a debate topic
   - Select your Ollama model
   - Configure 2-3 agents (name, personality, position)
   - Set number of rounds
   - Click "Start Debate"

2. **Watch the agents debate!**

## Example Topics to Try

- "Should AI development be regulated?"
- "Is remote work better than office work?"
- "Should social media platforms be held responsible for content?"
- "Is space exploration worth the cost?"
- "Should college education be free?"

## Tips

- **Start with 2-3 rounds** to see how it works
- **Use different personalities** for more interesting debates
- **Try different models** to see how they behave differently
- **Keep positions clear** - agents work better with well-defined stances

## Troubleshooting

**Problem**: "Could not connect to Ollama"
- **Solution**: Make sure `ollama serve` is running

**Problem**: Model not found
- **Solution**: Run `ollama pull <model-name>` first

**Problem**: Slow responses
- **Solution**: Use a smaller model or reduce rounds

Enjoy your debates! 🎉

