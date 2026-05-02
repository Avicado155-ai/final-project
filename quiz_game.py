import tkinter as tk
from tkinter import messagebox, font
import random


QUESTIONS = [
    {
        #Correct
        "question": "What food is most common eaten in the USA?",
        "options": ["Hot Dogs", "French Fries", "Hamburgers", "Pizza"],
        "answer": 2,
    },
    {
        #Correct
        "question": "How many donuts are eaten in a day?",
        "options": ["5 Billion +", "10 Billion +", "10,000", "7,000"],
        "answer": 1,
    },
    {
        #Correct
        "question": "What is the most popular ice cream flavor??",
        "options": ["Vanilla", "Chocolate", "Strawberry", "Mint Chip"],
        "answer": 0,
    },
    {
        #Correct
        "question": "What is the only fruit with seeds on the outside?",
        "options": ["Bananas", "Dragonfruit", "Kiwi", "Strawberrys"],
        "answer": 3,
    },
    {
        #Correct
        "question": "What is the most stolen food item?",
        "options": ["Apples", "Cheese", "Rice", "Chicken"],
        "answer": 1,
    },
    {
        #Correct 
        "question": "Which fruit is known as the 'alligator pear'?",
        "options": ["Avocados", "Pears", "Mangos", "Figs"],
        "answer": 1,
    },
    {
        #Correct
        "question": "What is the #1 best-selling chocolate bar??",
        "options": ["Hershey", "Twix", "Snickers", "Kit Kat"],
        "answer": 2,
    },
    {
        #Correct
        "question": "What is the oldest soft drink in the USA?",
        "options": ["Sprite", "Pepsi", "Coke", "Dr. Pepper"],
        "answer": 3,
    },
    {
        #Correct
        "question": "What is the most famous pizza topping in the USA?",
        "options": ["Cheese", "Pepperoni", "Pinapple", "Olives"],
        "answer": 0,
    },
    {
        #Correct
        "question": "What was the first Jell-O flavor every created?",
        "options": ["Strawberry", "Raspberry", "Orange","All of the above"],
        "answer": 3,
    },
]


class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Quiz Game")
        self.root.geometry("640x480")
        self.root.configure(bg="#1e1e2e")
        self.root.resizable(False, False)

        self.title_font = font.Font(family="Helvetica", size=20, weight="bold")
        self.question_font = font.Font(family="Helvetica", size=14, weight="bold")
        self.option_font = font.Font(family="Helvetica", size=12)
        self.info_font = font.Font(family="Helvetica", size=11)

        self.questions = random.sample(QUESTIONS, len(QUESTIONS))
        self.index = 0
        self.score = 0
        self.selected = tk.IntVar(value=-1)

        self.build_ui()
        self.show_question()

    def build_ui(self):
        header = tk.Label(
            self.root,
            text="Python Quiz Game",
            font=self.title_font,
            fg="#f5c2e7",
            bg="#1e1e2e",
            pady=15,
        )
        header.pack()

        self.info_label = tk.Label(
            self.root,
            text="",
            font=self.info_font,
            fg="#a6adc8",
            bg="#1e1e2e",
        )
        self.info_label.pack(pady=(0, 10))

        self.question_label = tk.Label(
            self.root,
            text="",
            font=self.question_font,
            fg="#cdd6f4",
            bg="#1e1e2e",
            wraplength=560,
            justify="center",
        )
        self.question_label.pack(pady=10)

        self.options_frame = tk.Frame(self.root, bg="#1e1e2e")
        self.options_frame.pack(pady=10)

        self.option_buttons = []
        for i in range(4):
            rb = tk.Radiobutton(
                self.options_frame,
                text="",
                variable=self.selected,
                value=i,
                font=self.option_font,
                fg="#cdd6f4",
                bg="#313244",
                selectcolor="#45475a",
                activebackground="#45475a",
                activeforeground="#cdd6f4",
                indicatoron=False,
                width=40,
                pady=8,
                anchor="w",
                padx=15,
                bd=0,
                highlightthickness=0,
            )
            rb.pack(pady=5)
            self.option_buttons.append(rb)

        self.submit_button = tk.Button(
            self.root,
            text="Submit",
            font=self.option_font,
            bg="#89b4fa",
            fg="#1e1e2e",
            activebackground="#74c7ec",
            activeforeground="#1e1e2e",
            width=15,
            pady=6,
            bd=0,
            command=self.submit_answer,
        )
        self.submit_button.pack(pady=15)

    def show_question(self):
        self.selected.set(-1)
        q = self.questions[self.index]
        self.info_label.config(
            text=f"Question {self.index + 1} of {len(self.questions)}   |   Score: {self.score}"
        )
        self.question_label.config(text=q["question"])
        for i, option in enumerate(q["options"]):
            self.option_buttons[i].config(text=f"  {chr(65 + i)}.  {option}")

    def submit_answer(self):
        choice = self.selected.get()
        if choice == -1:
            messagebox.showwarning("No selection", "Please select an answer before submitting.")
            return

        correct = self.questions[self.index]["answer"]
        if choice == correct:
            self.score += 1
            messagebox.showinfo("Correct!", "That's the right answer.")
        else:
            right_text = self.questions[self.index]["options"][correct]
            messagebox.showerror("Wrong", f"The correct answer was: {right_text}")

        self.index += 1
        if self.index >= len(self.questions):
            self.show_results()
        else:
            self.show_question()

    def show_results(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(
            self.root,
            text="Quiz Complete!",
            font=self.title_font,
            fg="#f5c2e7",
            bg="#1e1e2e",
            pady=20,
        ).pack()

        total = len(self.questions)
        percent = int((self.score / total) * 100)
        if percent >= 80:
            comment = "Excellent work!"
        elif percent >= 50:
            comment = "Nice job!"
        else:
            comment = "Keep practicing!"

        tk.Label(
            self.root,
            text=f"Your score: {self.score} / {total}  ({percent}%)",
            font=self.question_font,
            fg="#cdd6f4",
            bg="#1e1e2e",
            pady=10,
        ).pack()

        tk.Label(
            self.root,
            text=comment,
            font=self.option_font,
            fg="#a6e3a1",
            bg="#1e1e2e",
            pady=5,
        ).pack()

        tk.Button(
            self.root,
            text="Play Again",
            font=self.option_font,
            bg="#89b4fa",
            fg="#1e1e2e",
            activebackground="#74c7ec",
            width=15,
            pady=6,
            bd=0,
            command=self.restart,
        ).pack(pady=15)

        tk.Button(
            self.root,
            text="Quit",
            font=self.option_font,
            bg="#f38ba8",
            fg="#1e1e2e",
            activebackground="#eba0ac",
            width=15,
            pady=6,
            bd=0,
            command=self.root.destroy,
        ).pack()

    def restart(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.questions = random.sample(QUESTIONS, len(QUESTIONS))
        self.index = 0
        self.score = 0
        self.selected = tk.IntVar(value=-1)
        self.build_ui()
        self.show_question()


def main():
    root = tk.Tk()
    QuizApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
