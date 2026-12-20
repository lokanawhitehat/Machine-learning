#!/usr/bin/env python3
"""
Launcher script for Salary Predictor
Simple one-command execution
"""

import subprocess
import sys
import os

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    main_script = os.path.join(script_dir, 'salary_predictor.py')
    
    print("""
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║              🎯 SALARY PREDICTION SYSTEM 🎯               ║
║                                                            ║
║          Launching Gradio Web Interface...                ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝

Your browser will open automatically.
If not, navigate to: http://localhost:7860

Press Ctrl+C to stop the server.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    """)
    
    try:
        subprocess.run([sys.executable, main_script], check=False)
    except KeyboardInterrupt:
        print("\n\n✋ Server stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
