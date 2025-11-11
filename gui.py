"""
Simplified GUI interface for two-agent debate system.
User provides an argument, and two LLMs debate (one supporting, one opposing).
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
from typing import Optional, List
from agent import Agent
from debate_orchestrator import DebateOrchestrator
import requests


class DebateGUI:
    """Simplified GUI for two-agent debate."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Two-Agent Debate System")
        self.root.geometry("1200x800")
        
        self.orchestrator: Optional[DebateOrchestrator] = None
        self.is_debating = False
        self.available_models = []
        
        self.setup_ui()
        self.load_available_models()
        
    def setup_ui(self):
        """Set up the user interface."""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Left panel - Configuration
        config_frame = ttk.LabelFrame(main_frame, text="Configuration", padding="15")
        config_frame.grid(row=0, column=0, rowspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        config_frame.configure(width=300)
        
        # Argument input
        ttk.Label(config_frame, text="Enter Your Argument:", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.argument_entry = scrolledtext.ScrolledText(config_frame, width=35, height=6, wrap=tk.WORD, font=("Arial", 9))
        self.argument_entry.insert(1.0, "AI development should be regulated to prevent potential harm to society.")
        self.argument_entry.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=5)
        
        # Model selection
        ttk.Label(config_frame, text="Ollama Model:", font=("Arial", 10, "bold")).grid(row=2, column=0, sticky=tk.W, pady=(15, 5))
        self.model_var = tk.StringVar(value="llama3.1:8b")
        self.model_combo = ttk.Combobox(config_frame, textvariable=self.model_var, width=32, state="readonly")
        self.model_combo.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=5)
        self.model_combo['values'] = ["Loading models..."]
        
        # Refresh models button
        refresh_btn = ttk.Button(config_frame, text="🔄 Refresh Models", command=self.load_available_models, width=32)
        refresh_btn.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=5)
        
        # Rounds
        ttk.Label(config_frame, text="Number of Rounds:", font=("Arial", 10, "bold")).grid(row=5, column=0, sticky=tk.W, pady=(15, 5))
        self.rounds_var = tk.StringVar(value="5")
        rounds_spin = ttk.Spinbox(config_frame, from_=1, to=20, textvariable=self.rounds_var, width=29)
        rounds_spin.grid(row=6, column=0, sticky=(tk.W, tk.E), pady=5)
        
        # Agent info
        ttk.Label(config_frame, text="Agents:", font=("Arial", 10, "bold")).grid(row=7, column=0, sticky=tk.W, pady=(15, 5))
        agent_info = ttk.Label(
            config_frame, 
            text="✅ Supporter: Argues FOR your argument\n❌ Opponent: Argues AGAINST your argument",
            justify=tk.LEFT,
            font=("Arial", 9)
        )
        agent_info.grid(row=8, column=0, sticky=tk.W, pady=5)
        
        # Control buttons
        button_frame = ttk.Frame(config_frame)
        button_frame.grid(row=9, column=0, pady=20, sticky=(tk.W, tk.E))
        
        self.start_button = ttk.Button(button_frame, text="▶ Start Debate", command=self.start_debate, width=15)
        self.start_button.grid(row=0, column=0, padx=2, sticky=(tk.W, tk.E))
        
        self.stop_button = ttk.Button(button_frame, text="⏹ Stop", command=self.stop_debate, state=tk.DISABLED, width=15)
        self.stop_button.grid(row=0, column=1, padx=2, sticky=(tk.W, tk.E))
        
        self.reset_button = ttk.Button(button_frame, text="🔄 Reset", command=self.reset_debate, width=32)
        self.reset_button.grid(row=1, column=0, columnspan=2, pady=5, sticky=(tk.W, tk.E))
        
        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)
        
        # Right panel - Debate display
        display_frame = ttk.LabelFrame(main_frame, text="Debate - Agent Interactions", padding="10")
        display_frame.grid(row=0, column=1, rowspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        display_frame.columnconfigure(0, weight=1)
        display_frame.rowconfigure(0, weight=1)
        
        # Debate text area with tags for formatting
        self.debate_text = scrolledtext.ScrolledText(
            display_frame, 
            wrap=tk.WORD, 
            width=70, 
            height=40,
            font=("Consolas", 10),
            bg="#1e1e1e",
            fg="#d4d4d4",
            insertbackground="#ffffff"
        )
        self.debate_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure text tags for different message types
        self.debate_text.tag_config("topic", foreground="#4ec9b0", font=("Consolas", 11, "bold"))
        self.debate_text.tag_config("supporter", foreground="#4fc1ff", font=("Consolas", 10, "bold"))
        self.debate_text.tag_config("opponent", foreground="#f48771", font=("Consolas", 10, "bold"))
        self.debate_text.tag_config("thinking", foreground="#ce9178", font=("Consolas", 9, "italic"))
        self.debate_text.tag_config("round", foreground="#dcdcaa", font=("Consolas", 10, "bold"))
        self.debate_text.tag_config("normal", foreground="#d4d4d4")
        self.debate_text.tag_config("separator", foreground="#858585")
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready. Enter an argument and click 'Start Debate'.")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
    def load_available_models(self):
        """Load available Ollama models."""
        try:
            response = requests.get("http://localhost:11434/api/tags", timeout=5)
            if response.status_code == 200:
                data = response.json()
                models = [model['name'] for model in data.get('models', [])]
                if models:
                    self.available_models = models
                    self.model_combo['values'] = models
                    if models and self.model_var.get() not in models:
                        self.model_var.set(models[0])
                    self.status_var.set(f"Found {len(models)} model(s). Ready to debate.")
                else:
                    self.model_combo['values'] = ["No models found"]
                    self.status_var.set("No Ollama models found. Pull a model first: ollama pull llama3.2")
            else:
                self.model_combo['values'] = ["Error loading models"]
                self.status_var.set("Error loading models from Ollama.")
        except requests.exceptions.ConnectionError:
            self.model_combo['values'] = ["Ollama not running"]
            self.status_var.set("⚠ Ollama is not running. Start it with: ollama serve")
        except Exception as e:
            self.model_combo['values'] = ["Error"]
            self.status_var.set(f"Error: {str(e)}")
    
    def add_message(self, message: str, tag: str = "normal"):
        """Add a formatted message to the debate display."""
        self.debate_text.insert(tk.END, message + "\n", tag)
        self.debate_text.see(tk.END)
        self.root.update_idletasks()
    
    def update_status(self, message: str):
        """Update status bar."""
        self.status_var.set(message)
        self.root.update_idletasks()
    
    def create_agents(self) -> List[Agent]:
        """Create two agents: supporter and opponent."""
        model = self.model_var.get()
        argument = self.argument_entry.get(1.0, tk.END).strip()
        
        if not argument:
            return []
        
        # Supporter agent
        supporter = Agent(
            name="Supporter",
            personality="Logical, persuasive, and supportive. Uses evidence and reasoning.",
            position=f"SUPPORTS the argument: '{argument}'",
            model=model
        )
        
        # Opponent agent
        opponent = Agent(
            name="Opponent",
            personality="Critical, analytical, and skeptical. Challenges assumptions and finds weaknesses.",
            position=f"OPPOSES the argument: '{argument}'",
            model=model
        )
        
        return [supporter, opponent]
    
    def start_debate(self):
        """Start the debate in a separate thread."""
        if self.is_debating:
            messagebox.showwarning("Warning", "Debate is already running!")
            return
        
        argument = self.argument_entry.get(1.0, tk.END).strip()
        if not argument:
            messagebox.showerror("Error", "Please enter an argument!")
            return
        
        model = self.model_var.get()
        if not model or model in ["Loading models...", "No models found", "Ollama not running", "Error"]:
            messagebox.showerror("Error", "Please select a valid Ollama model!")
            return
        
        agents = self.create_agents()
        if len(agents) != 2:
            messagebox.showerror("Error", "Failed to create agents!")
            return
        
        try:
            max_rounds = int(self.rounds_var.get())
        except ValueError:
            messagebox.showerror("Error", "Invalid number of rounds!")
            return
        
        # Create orchestrator
        self.orchestrator = DebateOrchestrator(argument, agents, max_rounds)
        
        # Update UI
        self.is_debating = True
        self.start_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self.argument_entry.config(state=tk.DISABLED)
        self.model_combo.config(state=tk.DISABLED)
        
        # Clear and setup debate display
        self.debate_text.delete(1.0, tk.END)
        self.add_message("=" * 80, "separator")
        self.add_message(f"ARGUMENT TO DEBATE:", "topic")
        self.add_message(f"{argument}", "normal")
        self.add_message("=" * 80, "separator")
        self.add_message(f"\n👥 Participants:", "normal")
        self.add_message(f"  ✅ Supporter: Argues FOR the argument", "supporter")
        self.add_message(f"  ❌ Opponent: Argues AGAINST the argument", "opponent")
        self.add_message(f"\n📊 Model: {model} | Rounds: {max_rounds}\n", "normal")
        self.add_message("=" * 80, "separator")
        self.add_message("", "normal")
        
        # Start debate in separate thread
        thread = threading.Thread(target=self.run_debate, daemon=True)
        thread.start()
    
    def run_debate(self):
        """Run the debate rounds."""
        try:
            while self.is_debating and self.orchestrator.current_round < self.orchestrator.max_rounds:
                round_num = self.orchestrator.current_round + 1
                self.add_message(f"\n{'='*80}", "separator")
                self.add_message(f"ROUND {round_num}", "round")
                self.add_message(f"{'='*80}\n", "separator")
                
                # Each agent speaks
                for agent in self.orchestrator.agents:
                    # Show thinking
                    thinking_msg = f"🤔 {agent.name} is thinking..."
                    self.add_message(thinking_msg, "thinking")
                    self.update_status(thinking_msg)
                    
                    # Get debate context and recent messages
                    context = self.orchestrator.get_debate_context()
                    recent_messages = self.orchestrator.get_recent_messages(agent)
                    
                    # Generate response
                    response = agent.generate_response(
                        topic=self.orchestrator.topic,
                        debate_context=context,
                        other_agents_messages=recent_messages
                    )
                    
                    # Store in history
                    entry = {
                        "round": round_num,
                        "agent": agent.name,
                        "message": response
                    }
                    self.orchestrator.debate_history.append(entry)
                    
                    # Display response
                    tag = "supporter" if agent.name == "Supporter" else "opponent"
                    self.add_message(f"\n{agent.name}:", tag)
                    self.add_message(f"{response}\n", "normal")
                    self.update_status(f"💬 {agent.name} responded")
                    
                    if not self.is_debating:
                        break
                
                # Increment round counter
                self.orchestrator.current_round += 1
                
                # Small delay between rounds
                if self.is_debating:
                    import time
                    time.sleep(0.5)
            
            if not self.is_debating:
                self.add_message("\n" + "=" * 80, "separator")
                self.add_message("⏹️ Debate stopped by user.", "normal")
            else:
                self.add_message("\n" + "=" * 80, "separator")
                self.add_message("✅ Debate finished!", "normal")
                stats = self.orchestrator.get_statistics()
                self.add_message(f"\n📊 Statistics:", "normal")
                self.add_message(f"   Total Rounds: {stats['rounds']}", "normal")
                self.add_message(f"   Total Messages: {stats['total_messages']}", "normal")
                
        except Exception as e:
            self.add_message(f"\n❌ Error: {str(e)}", "normal")
            self.update_status(f"Error: {str(e)}")
        finally:
            self.is_debating = False
            self.start_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)
            self.argument_entry.config(state=tk.NORMAL)
            self.model_combo.config(state="readonly")
    
    def stop_debate(self):
        """Stop the ongoing debate."""
        self.is_debating = False
        if self.orchestrator:
            self.orchestrator.is_running = False
    
    def reset_debate(self):
        """Reset the debate."""
        self.stop_debate()
        if self.orchestrator:
            self.orchestrator.reset()
        self.debate_text.delete(1.0, tk.END)
        self.update_status("Debate reset. Ready for a new debate.")


def main():
    """Main entry point."""
    root = tk.Tk()
    app = DebateGUI(root)
    # Bring window to front
    root.lift()
    root.attributes('-topmost', True)
    root.after_idle(root.attributes, '-topmost', False)
    root.mainloop()


if __name__ == "__main__":
    main()
