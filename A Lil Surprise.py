import tkinter as tk
import random
import time
import threading

# random cute messages 💌
messages = [
    "Every time I see you smile, my world gets brighter ✨",
    "You make ordinary moments feel magical 🪄",
    "Not gonna lie... you're kinda my favorite person 🫶",
    "You're the plot twist my life needed 📖💘",
    "Somehow, everything feels better when you’re around ☀️"
]

# main window
root = tk.Tk()
root.title("💌 A lil surprise 💌")
root.geometry("480x500")
root.configure(bg="#ffe6f2")
root.resizable(False, False)

# typing intro animation
intro_text = "🌸 Hey cutie 🌸"
typed_label = tk.Label(root, text="", font=("Comic Sans MS", 26, "bold"), bg="#ffe6f2", fg="#ff4d88")
typed_label.pack(pady=30)

def type_text():
    for i in range(len(intro_text)+1):
        typed_label.config(text=intro_text[:i])
        root.update()
        time.sleep(0.08)

threading.Thread(target=type_text).start()

# heart animation ❤️
hearts = ["❤️", "💖", "💘", "💕", "💓", "💗"]
heart_label = tk.Label(root, text="", font=("Arial", 35), bg="#ffe6f2")
heart_label.place(x=210, y=400)

def animate_heart():
    for _ in range(6):
        heart_label.config(text=random.choice(hearts))
        root.update()
        time.sleep(0.2)
    heart_label.config(text="")

# message label
message_label = tk.Label(root,
                         text="",
                         font=("Comic Sans MS", 14, "italic"),
                         wraplength=420,
                         bg="#ffe6f2",
                         fg="#ff4d88",
                         justify="center")
message_label.pack(pady=30)

# show random message on button click
def show_message():
    animate_heart()
    msg = random.choice(messages)
    message_label.config(text=f"💌 {msg} 💌")

# --------- Goodbye Page ----------
def open_goodbye_page():
    for widget in root.winfo_children():
        widget.destroy()

    root.configure(bg="#fff0f5")
    goodbye_title = tk.Label(root, text="🌸 Wait before you go... 🌸",
                              font=("Comic Sans MS", 24, "bold"),
                              bg="#fff0f5", fg="#ff4d88")
    goodbye_title.pack(pady=40)

    goodbye_msg = tk.Label(root,
        text="Just wanted to say...\n\nYou're one of the best parts of my day 🥺💗\n\nThank you for existing 🌍✨",
        font=("Comic Sans MS", 16, "italic"),
        wraplength=420,
        bg="#fff0f5",
        fg="#ff4d88",
        justify="center")
    goodbye_msg.pack(pady=40)

    final_heart = tk.Label(root, text="💘", font=("Arial", 50), bg="#fff0f5")
    final_heart.pack(pady=10)

    close_btn = tk.Button(root,
                          text="👋 Close Now",
                          font=("Comic Sans MS", 16, "bold"),
                          bg="#ff4d88",
                          fg="white",
                          activebackground="#ff80b3",
                          relief="raised",
                          bd=5,
                          command=root.destroy)
    close_btn.pack(pady=30)

# main button
btn = tk.Button(root,
                text="💘 Tap for a secret 💘",
                font=("Comic Sans MS", 16, "bold"),
                bg="#ff4d88",
                fg="white",
                activebackground="#ff80b3",
                relief="raised",
                bd=5,
                command=show_message)
btn.pack(pady=10)

# close button now opens goodbye page
bye_btn = tk.Button(root,
                    text="👋 Close App",
                    font=("Comic Sans MS", 14, "bold"),
                    bg="#ffcce0",
                    fg="#ff4d88",
                    activebackground="#ff99cc",
                    relief="groove",
                    command=open_goodbye_page)
bye_btn.pack(pady=10)

# footer
footer = tk.Label(root,
                  text="💫 Made with 💖 just for you 💫",
                  font=("Comic Sans MS", 10),
                  bg="#ffe6f2",
                  fg="#ff4d88")
footer.pack(side="bottom", pady=20)

root.mainloop()
