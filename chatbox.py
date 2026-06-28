import tkinter as tk
from tkinter import scrolledtext
import random

# --- AI Response Logic (Mock) ---
def get_ai_response(user_message):
    """
    This is where you would normally connect to an AI API 
    (like Google Gemini, OpenAI, etc.). 
    For now, it returns simulated responses.
    """
    user_message = user_message.lower()
    
    if "hello" in user_message or "hi" in user_message:
        return "Hello there! How can I help you today?"
    elif "developer" in user_message or "who made you" in user_message:
        return "I was proudly developed by Satyaa Yadav 🫶🏻❤️ !"
    elif "bye" in user_message:
        return "Goodbye! Have a great day."
    else:
        responses = [
            "That's very interesting. Tell me more!",
            "I'm currently a funny bot, but I'm learning.",
            "Could you elaborate on that?",
            "Fascinating! As an AI developed by Satyaa Yadav, I love learning new things."
        ]
        return random.choice(responses)

# --- GUI Application ---
def send_message(event=None):
    user_text = entry_box.get()
    
    if user_text.strip() != "":
        # Enable the text area to insert new messages
        chat_area.config(state=tk.NORMAL)
        
        # Insert User Message
        chat_area.insert(tk.END, "You: " + user_text + "\n", "user_tag")
        
        # Get and Insert AI Message
        ai_reply = get_ai_response(user_text)
        chat_area.insert(tk.END, "AI: " + ai_reply + "\n\n", "ai_tag")
        
        # Disable text area to prevent manual typing in the chat log
        chat_area.config(state=tk.DISABLED)
        
        # Auto-scroll to the bottom
        chat_area.yview(tk.END)
        
        # Clear the input box
        entry_box.delete(0, tk.END)

# --- Main Window Setup ---
root = tk.Tk()
root.title("AI Chat Box | Developer: Satyaa Yadav ❤️🫶🏻")
root.geometry("450x600")
root.configure(bg="#2b2b2b")

# --- Chat History Area ---
chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, bg="#1e1e1e", fg="#ffffff", font=("Helvetica", 12))
chat_area.place(x=10, y=10, width=430, height=480)
chat_area.config(state=tk.DISABLED)

# Tag configurations for different text colors
chat_area.tag_config("user_tag", foreground="#00fa9a")  # Green for User
chat_area.tag_config("ai_tag", foreground="#00bfff")    # Blue for AI
chat_area.tag_config("system_tag", foreground="#ffd700")# Gold for System messages

# Welcome Message
chat_area.config(state=tk.NORMAL)
chat_area.insert(tk.END, "System: Welcome to the AI Chat! (Developed by Satyaa Yadav ❤️🫶🏻)\n\n", "system_tag")
chat_area.config(state=tk.DISABLED)

# --- User Input Box ---
entry_box = tk.Entry(root, bg="#3c3c3c", fg="#ffffff", font=("Helvetica", 12), insertbackground="white")
entry_box.place(x=10, y=510, width=330, height=40)
# Bind the "Enter" key to send messages
root.bind('<Return>', send_message)

# --- Enter ---
send_button = tk.Button(root, text="Send", font=("Helvetica", 12, "bold"), bg="#140B0B", fg="white", command=send_message)
send_button.place(x=350, y=510, width=90, height=40)

# --- Footer Label ---
footer_label = tk.Label(root, text="Powered by Python | Dev: Satyaa Yadav", bg="#bfb7b7", fg="#8B3B3B", font=("Helvetica", 9))
footer_label.place(x=10, y=565)

# Run the application
root.mainloop()