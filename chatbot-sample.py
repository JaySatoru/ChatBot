import tkinter as tk
from nltk.chat.util import Chat, reflections

pairs = [
    (r"hi|hello|hey", ["Hello!", "Hey there!", "Hi!"]),
    (r"what is your name?", ["I'm a chatbot created using NLTK.", "You can call me PyBot!"]),
    (r"how are you?", ["I'm doing fine, thank you.", "I'm great! How about you?"]),
    (r"what (.*) you do?", ["I can chat with you and make your day better!"]),
    (r"bye", ["Goodbye! Take care!", "See you later!"]),
]

chatbot = Chat(pairs, reflections)

# --- GUI Setup ---
root = tk.Tk()
root.title("PyBot Chatbot")
root.geometry("450x550")
root.configure(bg="#2b2b2b")

chat_log = tk.Text(root, bg="#1e1e1e", fg="white", wrap=tk.WORD, state=tk.DISABLED)
chat_log.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry = tk.Entry(root, bg="#333", fg="white")
entry.pack(padx=10, pady=5, fill=tk.X)

def send_message(event=None):
    user_msg = entry.get().strip()
    if not user_msg:
        return
    chat_log.config(state=tk.NORMAL)
    chat_log.insert(tk.END, f"You: {user_msg}\n")
    entry.delete(0, tk.END)

    response = chatbot.respond(user_msg)
    if not response:
        response = "Sorry, I didn’t understand that."
    chat_log.insert(tk.END, f"PyBot: {response}\n\n")
    chat_log.config(state=tk.DISABLED)
    chat_log.see(tk.END)
    if user_msg.lower() == "bye":
        root.after(1000, root.destroy)

send_button = tk.Button(root, text="Send", command=send_message, bg="#0078d7", fg="white")
send_button.pack(pady=5)

entry.bind("<Return>", send_message)

chat_log.config(state=tk.NORMAL)
chat_log.insert(tk.END, "PyBot: Hello! Type 'bye' to exit.\n\n")
chat_log.config(state=tk.DISABLED)

root.mainloop()
