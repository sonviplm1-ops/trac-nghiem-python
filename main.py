import tkinter as tk
from tkinter import messagebox
import json
import random

# Load questions
with open("questions.json", "r", encoding="utf-8") as f:
    questions = json.load(f)

current_index = 0
score = 0
hints_used = 0
game_mode = None  # "learn" hoặc "quiz"

def show_menu():
    """Hiển thị menu chính"""
    global game_mode
    
    # Xóa các widget hiện tại
    for widget in root.winfo_children():
        widget.destroy()
    
    # Title
    title = tk.Label(root, text="English Learning Game", font=("Arial", 24, "bold"), bg="#f0f0f0")
    title.pack(pady=30)
    
    # Subtitle
    subtitle = tk.Label(root, text="Chọn chế độ chơi", font=("Arial", 14), bg="#f0f0f0")
    subtitle.pack(pady=10)
    
    # Quiz button
    quiz_btn = tk.Button(root, text="🎮 Quiz Mode\n(Trả lời và kiếm điểm)", 
                        command=lambda: start_game("quiz"), 
                        font=("Arial", 12, "bold"), 
                        bg="#4CAF50", fg="white", 
                        width=30, height=4, padx=20, pady=20)
    quiz_btn.pack(pady=15)
    
    # Learn button
    learn_btn = tk.Button(root, text="📚 Learning Mode\n(Xem tất cả câu hỏi và học)", 
                         command=lambda: start_game("learn"), 
                         font=("Arial", 12, "bold"), 
                         bg="#2196F3", fg="white", 
                         width=30, height=4, padx=20, pady=20)
    learn_btn.pack(pady=15)

def start_game(mode):
    """Bắt đầu game với chế độ được chọn"""
    global game_mode, current_index, score, hints_used
    
    game_mode = mode
    current_index = 0
    score = 0
    hints_used = 0
    
    shuffled_questions = questions.copy()
    random.shuffle(shuffled_questions)
    
    # Xóa các widget
    for widget in root.winfo_children():
        widget.destroy()
    
    if mode == "quiz":
        setup_quiz_ui(shuffled_questions)
    else:
        setup_learn_ui(shuffled_questions)
    
    load_question()

def setup_quiz_ui(q_list):
    """Thiết lập giao diện Quiz Mode"""
    global quiz_questions
    quiz_questions = q_list
    
    # Title
    title = tk.Label(root, text="Quiz Mode", font=("Arial", 20, "bold"), bg="#f0f0f0", fg="#4CAF50")
    title.pack(pady=10)
    
    # Progress
    global progress_label
    progress_label = tk.Label(root, text=f"Question 1/{len(quiz_questions)}", font=("Arial", 10), bg="#f0f0f0")
    progress_label.pack()
    
    # Question
    global question_label, entry, result_label, hint_label, def_label, score_label, submit_btn, hint_btn, skip_btn, back_btn
    
    question_label = tk.Label(root, text="", font=("Arial", 14, "bold"), wraplength=500, bg="#f0f0f0")
    question_label.pack(pady=20)
    
    # Entry
    entry = tk.Entry(root, font=("Arial", 14), width=40)
    entry.pack(pady=10)
    entry.bind("<Return>", lambda e: check_answer())
    entry.focus()
    
    # Buttons frame
    buttons_frame = tk.Frame(root, bg="#f0f0f0")
    buttons_frame.pack(pady=10)
    
    submit_btn = tk.Button(buttons_frame, text="Submit", command=check_answer, font=("Arial", 11), bg="#4CAF50", fg="white", width=10)
    submit_btn.grid(row=0, column=0, padx=5)
    
    hint_btn = tk.Button(buttons_frame, text="Hint (0/2)", command=show_hint, font=("Arial", 11), bg="#2196F3", fg="white", width=10)
    hint_btn.grid(row=0, column=1, padx=5)
    
    skip_btn = tk.Button(buttons_frame, text="Skip", command=skip_question, font=("Arial", 11), bg="#FF9800", fg="white", width=10)
    skip_btn.grid(row=0, column=2, padx=5)
    
    def_btn = tk.Button(buttons_frame, text="Definition", command=show_definition, font=("Arial", 11), bg="#9C27B0", fg="white", width=10)
    def_btn.grid(row=0, column=3, padx=5)
    
    back_btn = tk.Button(buttons_frame, text="Back", command=show_menu, font=("Arial", 11), bg="#666", fg="white", width=10)
    back_btn.grid(row=0, column=4, padx=5)
    
    # Result message
    result_label = tk.Label(root, text="", font=("Arial", 12, "bold"), wraplength=500, bg="#f0f0f0")
    result_label.pack()
    
    # Hint message
    hint_label = tk.Label(root, text="", font=("Arial", 11), wraplength=500, bg="#f0f0f0")
    hint_label.pack(pady=5)
    
    # Definition message
    def_label = tk.Label(root, text="", font=("Arial", 11), wraplength=500, bg="#f0f0f0")
    def_label.pack(pady=5)
    
    # Score
    score_label = tk.Label(root, text=f"Score: 0/{len(quiz_questions)}", font=("Arial", 12, "bold"), bg="#f0f0f0")
    score_label.pack(pady=10)

def setup_learn_ui(q_list):
    """Thiết lập giao diện Learning Mode"""
    global learn_questions
    learn_questions = q_list
    
    # Title
    title = tk.Label(root, text="Learning Mode", font=("Arial", 20, "bold"), bg="#f0f0f0", fg="#2196F3")
    title.pack(pady=10)
    
    # Progress
    global progress_label, question_label, hint_label, def_label, learn_answer_label, learn_def_label
    global learn_nav_frame, prev_btn, next_btn, back_btn
    
    progress_label = tk.Label(root, text=f"Question 1/{len(learn_questions)}", font=("Arial", 10), bg="#f0f0f0")
    progress_label.pack()
    
    # Question
    question_label = tk.Label(root, text="", font=("Arial", 14, "bold"), wraplength=500, bg="#f0f0f0")
    question_label.pack(pady=20)
    
    # Answer frame
    answer_frame = tk.Frame(root, bg="#e8f5e9", relief=tk.RAISED, bd=2)
    answer_frame.pack(pady=15, padx=20, fill=tk.BOTH, expand=False)
    
    answer_label = tk.Label(answer_frame, text="Đáp án:", font=("Arial", 11, "bold"), bg="#e8f5e9")
    answer_label.pack(anchor="w", padx=10, pady=(10, 5))
    
    global learn_answer_label
    learn_answer_label = tk.Label(answer_frame, text="", font=("Arial", 13, "bold"), fg="#4CAF50", bg="#e8f5e9")
    learn_answer_label.pack(anchor="w", padx=10, pady=(0, 10))
    
    # Definition frame
    def_frame = tk.Frame(root, bg="#f3e5f5", relief=tk.RAISED, bd=2)
    def_frame.pack(pady=15, padx=20, fill=tk.BOTH, expand=False)
    
    def_label_title = tk.Label(def_frame, text="📖 Giải thích:", font=("Arial", 11, "bold"), bg="#f3e5f5")
    def_label_title.pack(anchor="w", padx=10, pady=(10, 5))
    
    global learn_def_label
    learn_def_label = tk.Label(def_frame, text="", font=("Arial", 12), wraplength=500, justify=tk.LEFT, bg="#f3e5f5")
    learn_def_label.pack(anchor="w", padx=10, pady=(0, 10))
    
    # Navigation buttons
    learn_nav_frame = tk.Frame(root, bg="#f0f0f0")
    learn_nav_frame.pack(pady=15)
    
    prev_btn = tk.Button(learn_nav_frame, text="← Previous", command=prev_question, font=("Arial", 11), bg="#FF9800", fg="white", width=15)
    prev_btn.grid(row=0, column=0, padx=5)
    
    next_btn = tk.Button(learn_nav_frame, text="Next →", command=next_question, font=("Arial", 11), bg="#2196F3", fg="white", width=15)
    next_btn.grid(row=0, column=1, padx=5)
    
    back_btn = tk.Button(learn_nav_frame, text="Back", command=show_menu, font=("Arial", 11), bg="#666", fg="white", width=15)
    back_btn.grid(row=0, column=2, padx=5)

def load_question():
    """Load câu hỏi hiện tại"""
    global current_index, hints_used
    
    if game_mode == "quiz":
        questions_list = quiz_questions
        
        if current_index < len(questions_list):
            question_label.config(text=questions_list[current_index]["sentence"])
            entry.delete(0, tk.END)
            result_label.config(text="")
            hints_used = 0
            hint_btn.config(state="normal", text="Hint (0/2)")
            skip_btn.config(state="normal")
            progress_label.config(text=f"Question {current_index + 1}/{len(questions_list)}")
            entry.focus()
        else:
            end_quiz()
    
    elif game_mode == "learn":
        questions_list = learn_questions
        
        if current_index < len(questions_list):
            question = questions_list[current_index]
            question_label.config(text=question["sentence"])
            learn_answer_label.config(text=question["answer"])
            
            if "definition" in question:
                learn_def_label.config(text=question["definition"])
            else:
                learn_def_label.config(text="Không có định nghĩa cho câu này")
            
            progress_label.config(text=f"Question {current_index + 1}/{len(questions_list)}")
            
            # Vô hiệu hóa nút Previous/Next khi ở đầu/cuối
            prev_btn.config(state="normal" if current_index > 0 else "disabled")
            next_btn.config(state="normal" if current_index < len(questions_list) - 1 else "disabled")

def check_answer():
    """Kiểm tra đáp án trong Quiz Mode"""
    global current_index, score, hints_used
    
    if game_mode != "quiz":
        return
    
    user_answer = entry.get().strip().lower()
    correct_answer = quiz_questions[current_index]["answer"].lower()
    
    if user_answer == correct_answer:
        result_label.config(text="✓ Correct!", fg="green")
        score += 1
    else:
        result_label.config(
            text=f"✗ Sai rồi! Đáp án đúng là: {correct_answer}", fg="red"
        )
    
    score_label.config(text=f"Score: {score}/{len(quiz_questions)}")
    current_index += 1
    root.after(1500, load_question)

def show_hint():
    """Hiển thị gợi ý trong Quiz Mode"""
    global hints_used
    
    if game_mode != "quiz":
        return
    
    if hints_used >= 2:
        hint_label.config(text="❌ Bạn đã dùng hết số gợi ý!", fg="red")
        return
    
    hints_used += 1
    correct_answer = quiz_questions[current_index]["answer"]
    
    if hints_used == 1:
        hint_text = f"💡 Độ dài: {len(correct_answer)} ký tự"
        hint_label.config(text=hint_text, fg="orange")
    elif hints_used == 2:
        words = correct_answer.split()
        hint_words = []
        for word in words:
            if len(word) <= 2:
                hint_words.append(word)
            else:
                hint_words.append(word[0] + "*" * (len(word) - 2) + word[-1])
        hint_text = f"💡 Gợi ý: {' '.join(hint_words)}"
        hint_label.config(text=hint_text, fg="blue")
    
    hint_btn.config(text=f"Hint ({hints_used}/2)")

def skip_question():
    """Bỏ qua câu trong Quiz Mode"""
    global current_index
    
    if game_mode != "quiz":
        return
    
    correct_answer = quiz_questions[current_index]["answer"]
    result_label.config(
        text=f"⏭️ Bỏ qua! Đáp án là: {correct_answer}", fg="orange"
    )
    score_label.config(text=f"Score: {score}/{len(quiz_questions)}")
    current_index += 1
    root.after(1500, load_question)

def show_definition():
    """Hiển thị định nghĩa trong Quiz Mode"""
    if game_mode != "quiz":
        return
    
    current_q = quiz_questions[current_index]
    if "definition" in current_q:
        definition_text = current_q["definition"]
    else:
        definition_text = "Không có định nghĩa cho câu này"
    
    def_label.config(text=f"📖 {definition_text}", fg="purple")

def prev_question():
    """Về câu trước trong Learning Mode"""
    global current_index
    
    if game_mode == "learn" and current_index > 0:
        current_index -= 1
        load_question()

def next_question():
    """Đến câu tiếp theo trong Learning Mode"""
    global current_index
    
    if game_mode == "learn" and current_index < len(learn_questions) - 1:
        current_index += 1
        load_question()

def end_quiz():
    """Kết thúc Quiz Mode"""
    question_label.config(text="🎉 Game Over!")
    result_label.config(text=f"Final Score: {score}/{len(quiz_questions)}")
    percentage = (score / len(quiz_questions)) * 100
    
    if percentage == 100:
        feedback = "Tuyệt vời! Bạn là người xuất sắc! 🌟"
    elif percentage >= 80:
        feedback = "Rất tốt! Bạn giỏi lắm! 👏"
    elif percentage >= 60:
        feedback = "Khá tốt! Hãy tiếp tục luyện tập! 💪"
    else:
        feedback = "Hãy cố gắng hơn! Bạn sẽ thành công! 🚀"
    
    def_label.config(text=f"{feedback}\n({percentage:.1f}%)", fg="green")
    
    submit_btn.config(state="disabled")
    hint_btn.config(state="disabled")
    skip_btn.config(state="disabled")

# UI setup
root = tk.Tk()
root.title("English Learning Game")
root.geometry("600x550")
root.config(bg="#f0f0f0")

# Khởi tạo biến toàn cục
quiz_questions = []
learn_questions = []

# Hiển thị menu chính
show_menu()

root.mainloop()
