"""
Main entry point for the Multi-Agent Debate System.
Run this file to start the GUI application.
"""

if __name__ == "__main__":
    print("Starting Multi-Agent Debate System...")
    print("Make sure Ollama is running on localhost:11434")
    try:
        from gui import main
        print("GUI module imported successfully")
        print("Opening window...")
        main()
    except Exception as e:
        print(f"Error starting application: {e}")
        import traceback
        traceback.print_exc()
        input("Press Enter to exit...")

