import speech_recognition as sr
import time
from datetime import datetime
import sys
import os

# --- 1. Data Configuration ---
# Simplified usernames for easier typing
USERS = {
    "admin": {"password": "123", "role": "admin"},
    "guest": {"password": "456", "role": "limited"}
}

def log_session(username, role, event_type, details):
    """Creates/Updates the log file immediately."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] User: {username} | Role: {role} | {event_type}: {details}\n"
    
    # This will create 'session_log.txt' in the same folder as your script
    with open("session_log.txt", "a") as log_file:
        log_file.write(log_entry)

def get_audio_input():
    recognizer = sr.Recognizer()
    # If your mic still doesn't pick up, remember to add (device_index=1) here
    with sr.Microphone() as source:
        print("\n[SYSTEM] Listening... Speak your command.")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = recognizer.listen(source, timeout=5)
            print("[SYSTEM] Processing voice...")
            text = recognizer.recognize_google(audio)
            return text.lower()
        except Exception as e:
            print(f"[ERROR] {e}")
            return None

def login():
    print("--- SECURE SYSTEM ACCESS ---")
    print("Available Users: 'admin' or 'guest'")
    
    # .strip() removes accidental spaces, .lower() ignores Capital Letters
    u_input = input("Username: ").strip().lower()
    p_input = input("Password: ").strip()
    
    if u_input in USERS and USERS[u_input]["password"] == p_input:
        user_role = USERS[u_input]["role"]
        print(f"\n✅ ACCESS GRANTED. Welcome, {u_input}.")
        # Log the successful login immediately
        log_session(u_input, user_role, "LOGIN", "User logged in successfully")
        return u_input, user_role
    else:
        print("\n❌ ACCESS DENIED. Invalid username or password.")
        return None, None

def main():
    # Attempt Login
    current_user, current_role = login()
    
    if not current_role:
        print("Program exiting due to failed login.")
        return 

    print(f"Role level: {current_role.upper()}")
    print("Try saying: 'Check Status', 'System Time', or 'Shut Down'.")

    while True:
        user_text = get_audio_input()

        if not user_text:
            continue

        print(f">> You said: '{user_text}'")
        
        # Log the voice command
        log_session(current_user, current_role, "VOICE_COMMAND", user_text)

        if "exit" in user_text or "bye" in user_text:
            print("Bot: Session Ended. Goodbye!")
            break 

        # --- Role-Based Logic ---
        elif "shut down" in user_text:
            if current_role == "admin":
                print("Bot: Admin verified. System shutting down...")
                log_session(current_user, current_role, "ACTION", "System Shutdown Executed")
                sys.exit()
            else:
                print("Bot: ACCESS DENIED. Only Admins can shut down.")
                log_session(current_user, current_role, "SECURITY_ALERT", "Unauthorized Shutdown Attempt")
            
        elif "status" in user_text:
            print("Bot: System is running normally.")
            
        elif "time" in user_text:
            now = datetime.now().strftime("%H:%M")
            print(f"Bot: The current time is {now}.")

        else:
            print("Bot: I understood the words, but that command isn't in my system.")

if __name__ == "__main__":
    main()