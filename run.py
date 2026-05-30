import subprocess
import sys

if __name__ == "__main__":
    print("Choose UI:")
    print("1. Streamlit (Recommended for demo)")
    print("2. Flask API")
    choice = input("Enter 1 or 2: ")
    
    if choice == "1":
        subprocess.run([sys.executable, "-m", "streamlit", "run", "ui/streamlit_app.py"])
    elif choice == "2":
        subprocess.run([sys.executable, "-m", "ui.flask_app"])