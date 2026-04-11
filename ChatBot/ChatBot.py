import tkinter as tk
import re
import random

responses = {
    "greeting": ["Hello! 😊", "Hi there! 👋", "Hey! How can I help you?"],
    "how_are_you": ["I'm doing great! 😄", "All good here!", "I'm fine!"],
    "name": ["I am your AI ChatBot 🤖", "Your AI assistant."],
    "help": ["I can help you with basic conversations."],
    "ai": ["AI stands for Artificial Intelligence 🤖"],
    "create": ["My Creator is Mr.Bhavesh Banait."],
    "default": ["Sorry, I didn't understand 😅", "Try something else!"]
}

def chatbot_response(user_input):
    user_input = user_input.lower()

    if re.search(r"\b(hi|hello|hey)\b", user_input):
        return random.choice(responses["greeting"])
    elif "how are you" in user_input:
        return random.choice(responses["how_are_you"])
    elif "your name" in user_input:
        return random.choice(responses["name"])
    elif "help" in user_input:
        return random.choice(responses["help"])
    elif "ai" in user_input:
        return random.choice(responses["ai"])
    elif re.search(r"\b(creator|founder)\b", user_input):
        return random.choice(responses["create"])
    elif "bye" in user_input:
        return "Goodbye! 👋"
    else:
        return random.choice(responses["default"])

def send_message(event=None):
    user_input = entry.get()
    if user_input.strip() == "":
        return

    add_message("You", user_input, "#00ffcc")
    entry.delete(0, tk.END)

    typing_label.pack()
    window.after(700, lambda: generate_response(user_input))

def generate_response(user_input):
    typing_label.pack_forget()
    response = chatbot_response(user_input)
    add_message("Bot", response, "#ffcc00")

def add_message(sender, message, color):
    frame = tk.Frame(chat_area, bg="#1e1e2f")
    frame.pack(fill="x", pady=5)

    anchor = "e" if sender == "You" else "w"

    label = tk.Label(frame, text=message,
                     bg="#2c2c3e",
                     fg=color,
                     font=("Arial", 11),
                     wraplength=300,
                     justify="left",
                     padx=10, pady=5)

    label.pack(anchor=anchor, padx=10)

    chat_canvas.update_idletasks()
    chat_canvas.yview_moveto(1.0)

window = tk.Tk()
window.title("AI ChatBot")
window.geometry("700x650")
window.config(bg="#1e1e2f")

center_frame = tk.Frame(window, bg="#1e1e2f")
center_frame.pack(expand=True)

chat_frame = tk.Frame(center_frame, bg="#1e1e2f", width=500, height=450)
chat_frame.pack()
chat_frame.pack_propagate(False)

chat_canvas = tk.Canvas(chat_frame, bg="#1e1e2f", highlightthickness=0)
chat_area = tk.Frame(chat_canvas, bg="#1e1e2f")

chat_area.bind(
    "<Configure>",
    lambda e: chat_canvas.configure(scrollregion=chat_canvas.bbox("all"))
)

chat_canvas.create_window((0, 0), window=chat_area, anchor="nw")
chat_canvas.pack(fill="both", expand=True)

def _on_mousewheel(event):
    chat_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

chat_canvas.bind_all("<MouseWheel>", _on_mousewheel)

typing_label = tk.Label(center_frame, text="Bot is typing...",
                        fg="#888",
                        bg="#1e1e2f",
                        font=("Arial", 10, "italic"))

input_frame = tk.Frame(center_frame, bg="#1e1e2f")
input_frame.pack(pady=15)

entry = tk.Entry(input_frame, width=40, font=("Arial", 12))
entry.pack(side=tk.LEFT, padx=10)

entry.bind("<Return>", send_message)

send_button = tk.Button(input_frame, text="Send",
                        command=send_message,
                        bg="#00ffcc",
                        fg="black",
                        font=("Arial", 10, "bold"))
send_button.pack(side=tk.LEFT)

window.mainloop()