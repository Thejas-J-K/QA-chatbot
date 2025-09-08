import google.generativeai as genai
import tkinter as tk
import threading

# 🔑 Configure Gemini API
genai.configure(api_key="AIzaSyCUjT_46oDWzeHSGfH9X1gkDIJ1_2Rguc8")   # <-- put your valid API key
model = genai.GenerativeModel("gemini-1.5-flash")

class ChatApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Chatbot")
        self.root.geometry("600x700")
        self.root.configure(bg="#ECE5DD")

        # --- Chat area (Canvas + Scrollbar) ---
        self.canvas = tk.Canvas(root, bg="#ECE5DD", highlightthickness=0)
        self.scrollbar = tk.Scrollbar(root, command=self.canvas.yview)
        # allow mouse wheel scroll
        self.canvas.bind_all("<MouseWheel>", lambda e: self.canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

        self.scroll_frame = tk.Frame(self.canvas, bg="#ECE5DD")

        self.scroll_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scroll_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="top", fill="both", expand=True, padx=5, pady=5)
        self.scrollbar.pack(side="right", fill="y")

        # --- Input area (BOTTOM FIXED) ---
        self.input_frame = tk.Frame(root, bg="#ECE5DD")
        self.input_frame.pack(side="bottom", fill="x", pady=10)

        self.entry = tk.Entry(self.input_frame, font=("Arial", 14))
        self.entry.pack(padx=10, pady=8, fill=tk.X, side="left", expand=True)
        self.entry.bind("<Return>", lambda event: self.get_response())

        self.send_btn = tk.Button(self.input_frame, text="Send", font=("Arial", 12, "bold"),
                                  bg="#25D366", fg="white", command=self.get_response)
        self.send_btn.pack(padx=10, pady=8, side="right")

    def add_message(self, msg, sender="user"):
        """Add message as bubble with padding (user left, bot right)"""
        bubble_frame = tk.Frame(self.scroll_frame, bg="#ECE5DD")
    


        if sender == "user":
            lbl = tk.Label(
                bubble_frame, text=msg, bg="#DCF8C6", fg="black",
                font=("Arial", 12), wraplength=350, padx=12, pady=8,
                relief="solid", bd=1
            )
            lbl.pack(anchor="w", padx=(20, 100), pady=5)  # user msg left with padding
            bubble_frame.pack(anchor="w", pady=2, padx=10)
        else:
            lbl = tk.Label(
                bubble_frame, text=msg, bg="#FFFFFF", fg="black",
                font=("Arial", 12), wraplength=350, padx=12, pady=8,
                relief="solid", bd=1
            )
            lbl.pack(anchor="e", padx=(200,100), pady=5)  # bot msg right with padding
            bubble_frame.pack(anchor="e", pady=2, padx=10)

        self.canvas.update_idletasks()
        self.canvas.yview_moveto(1.0)

    def get_response(self):
        user_input = self.entry.get().strip()
        if not user_input:
            return
        self.add_message(user_input, "user")
        self.entry.delete(0, tk.END)

        def fetch_response():
            try:
                response = model.generate_content(user_input)
                bot_reply = response.text
            except Exception as e:
                bot_reply = "⚠️ Error: " + str(e)
            self.add_message(bot_reply, "bot")

        threading.Thread(target=fetch_response, daemon=True).start()


# Run app
if __name__ == "__main__":
    root = tk.Tk()
    app = ChatApp(root)
    root.mainloop()
