import datetime
import os

LOG_FILE = "keylog.txt"

def get_input():
    """Captures user input from the terminal."""
    try:
        return input("Enter text (type 'exit' to quit): ")
    except EOFError:
        return "exit"

def save_log(text):
    """Saves the logged text with a timestamp to a file."""
    timestamp = datetime.datetime.now().strftime("%H:%M:%S")
    log_entry = f"[{timestamp}] User typed: {text}\n"
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(log_entry)
        return log_entry
    except Exception as e:
        print(f"Error saving log: {e}")
        return None

def display_log(log_entry):
    """Displays the log to the screen."""
    if log_entry:
        print(log_entry.strip())

def main():
    print("=== Safe & Ethical Keyboard Input Logger ===")
    print("WARNING: This program is for educational purposes only.")
    print("This logger ONLY captures input you enter into this prompt.")
    print("It does NOT capture background keystrokes or system-wide input.")
    print("-----------------------------------------------------")
    
    # 1. Ask user for consent before logging
    consent = input("Do you consent to having your input logged to 'keylog.txt'? (y/n): ").strip().lower()
    
    if consent not in ['y', 'yes']:
        print("Consent denied. Exiting safely.")
        return

    print("\n--- Logging Started ---\n")
    
    # 2. Capture keyboard input entered in the terminal
    while True:
        try:
            text = get_input()
            
            # Stop logging when user types "exit"
            if text.lower() == 'exit':
                print("\nExit command received. Stopping logging.")
                break
                
            # Handle empty input
            if not text:
                continue
                
            # Save logs into a file and display
            log_entry = save_log(text)
            display_log(log_entry)
            
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\nLogging interrupted by user. Exiting.")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
