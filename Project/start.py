"""
Quick Start Script for Research Intelligence System
"""
import sys
import subprocess

print("""
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║        🔬 Research Intelligence System - Quick Start            ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝

Choose how to run the system:

  1. 🌐 Web Interface (Streamlit) - Recommended for first-time users
  2. 🔌 API Server (FastAPI) - For developers and integrations
  3. 💻 CLI Interface - For command-line power users
  4. 📋 Main Menu - Interactive menu with all options

Enter your choice (1-4): """)

try:
    choice = input().strip()

    if choice == '1':
        print("\n🌐 Starting Web Interface on http://localhost:8503...")
        print("Press Ctrl+C to stop\n")
        subprocess.run([sys.executable, "-m", "streamlit", "run", "web_interface.py"])

    elif choice == '2':
        print("\n🔌 Starting API Server on http://localhost:8003...")
        print("📚 API Docs: http://localhost:8003/docs")
        print("Press Ctrl+C to stop\n")
        subprocess.run([sys.executable, "api_server.py"])

    elif choice == '3':
        print("\n💻 Launching CLI Interface...")
        print("Type --help for available commands\n")
        subprocess.run([sys.executable, "cli_interface.py", "--help"])

    elif choice == '4':
        print("\n📋 Starting Main Menu...\n")
        subprocess.run([sys.executable, "main.py"])

    else:
        print("\n❌ Invalid choice. Please run the script again and choose 1-4.")

except KeyboardInterrupt:
    print("\n\n👋 Goodbye!")
    sys.exit(0)
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    sys.exit(1)
