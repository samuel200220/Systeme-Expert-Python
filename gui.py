import tkinter as tk
from tkinter import messagebox, ttk
from rules import get_questions
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class ModernGUI:
    def __init__(self, engine, db):
        self.engine = engine
        self.db = db
        self.questions = get_questions()
        self.current_q_index = 0
        self.user_answers = {}

        self.root = tk.Tk()
        self.root.title("Maintenance Expert - Assistant Diagnostic")
        self.root.geometry("700x500")
        self.root.configure(bg="#f0f2f5")

        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        self.setup_ui()

    def setup_ui(self):
        # Header
        self.header = tk.Frame(self.root, bg="#1a73e8", height=80)
        self.header.pack(fill="x")
        
        tk.Label(
            self.header, 
            text="Assistant Maintenance Informatique", 
            fg="white", bg="#1a73e8", 
            font=("Helvetica", 18, "bold"),
            pady=20
        ).pack()

        # Main Content Area
        self.content_frame = tk.Frame(self.root, bg="#f0f2f5", pady=40)
        self.content_frame.pack(expand=True, fill="both")

        self.question_label = tk.Label(
            self.content_frame, 
            text="", 
            font=("Helvetica", 14),
            bg="#f0f2f5",
            wraplength=600
        )
        self.question_label.pack(pady=20)

        # Buttons
        self.btn_frame = tk.Frame(self.content_frame, bg="#f0f2f5")
        self.btn_frame.pack(pady=20)

        self.btn_yes = tk.Button(
            self.btn_frame, text="OUI", 
            command=lambda: self.next_question(True),
            bg="#2ecc71", fg="white", font=("Helvetica", 12, "bold"),
            width=10, relief="flat", padx=10, pady=5
        )
        self.btn_yes.pack(side="left", padx=20)

        self.btn_no = tk.Button(
            self.btn_frame, text="NON", 
            command=lambda: self.next_question(False),
            bg="#e74c3c", fg="white", font=("Helvetica", 12, "bold"),
            width=10, relief="flat", padx=10, pady=5
        )
        self.btn_no.pack(side="left", padx=20)

        self.update_question()

    def update_question(self):
        if self.current_q_index < len(self.questions):
            q_text = self.questions[self.current_q_index]['text']
            self.question_label.config(text=q_text)
        else:
            self.show_results()

    def next_question(self, answer):
        q = self.questions[self.current_q_index]
        self.user_answers[q['fact']] = answer
        self.engine.add_fact(q['fact'], answer)
        
        self.current_q_index += 1
        self.update_question()

    def show_results(self):
        results = self.engine.infer()
        
        # Clear frame
        for widget in self.content_frame.winfo_children():
            widget.destroy()

        if not results:
            tk.Label(
                self.content_frame, text="Aucun diagnostic précis trouvé.",
                font=("Helvetica", 14, "bold"), fg="#34495e", bg="#f0f2f5"
            ).pack(pady=20)
        else:
            tk.Label(
                self.content_frame, text="Diagnostics recommandés :",
                font=("Helvetica", 16, "bold"), fg="#1a73e8", bg="#f0f2f5"
            ).pack(pady=10)

            canvas_frame = tk.Frame(self.content_frame, bg="white")
            canvas_frame.pack(fill="both", expand=True, padx=20, pady=10)

            # Scrollable area for solutions
            for i, rule in enumerate(results[:3]): # Top 3
                diag = rule.conclusions.get("diagnosis", "")
                conf = rule.confidence * 100
                p_type = rule.conclusions.get("problem_type", "")
                
                card = tk.Frame(canvas_frame, bg="#ffffff", bd=1, relief="solid", pady=10, padx=10)
                card.pack(fill="x", pady=5)
                
                tk.Label(card, text=f"{diag}", font=("Helvetica", 12, "bold"), bg="white", fg="#2c3e50").pack(anchor="w")
                tk.Label(card, text=f"Type: {p_type} | Confiance: {conf}%", font=("Helvetica", 10), bg="white", fg="#7f8c8d").pack(anchor="w")
                
                if i == 0:
                    self.db.save_diagnostic(self.user_answers, diag, rule.confidence, p_type)

        tk.Button(
            self.content_frame, text="Recommencer", 
            command=self.reset,
            bg="#34495e", fg="white", font=("Helvetica", 11)
        ).pack(pady=20)

    def reset(self):
        self.current_q_index = 0
        self.user_answers = {}
        self.engine.clear_facts()
        self.questions = get_questions()

        for widget in self.root.winfo_children():
            widget.destroy()

        self.setup_ui()

    def run(self):
        self.root.mainloop()
