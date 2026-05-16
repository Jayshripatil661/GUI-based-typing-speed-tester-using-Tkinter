import tkinter as tk
import time
import random
import string

root = tk.Tk()

root.title("Typing Speed Tester")
root.geometry("1000x900")
texts=["Python is a high-level, general-purpose programming language known for its simplicity and readability. Created by Guido van Rossum and first released in 1991, it has grown into one of the world's most popular coding language.",
    "Provides libraries and frameworks such as Django and Flask for web development and tools like Pandas, TensorFlow and Scikit-learn for artificial intelligence, machine learning and data analysis.",
    "A software developer is a professional who designs, creates, tests, and maintains software applications and systems. They translate user needs into technical solutions."]




heading = tk.Label(
    root,
    text="Typing Speed Tester",
    bg="pink",fg="white",
    font=("Arial", 20, "bold")
)
heading.pack(pady=20)

sentence = tk.Label(
    root,
    text=texts[0],
    wraplength=450,
    justify="left",
    font=("Arial", 14)
)
sentence.pack(pady=10)

entry = tk.Text(
    root,
    width=60,
    height=5,
    font=("Arial", 14)
)
entry.pack(pady=10)

start_time=0
def start_test():

    global start_time
    global time_left
    start_time = time.time()
    time_left = 60
    countdown()

start_btn = tk.Button(
    root,
    text="Start",
    bg="blue",
    fg="white",
    font=("Arial", 12, "bold"),
    command=start_test
)
start_btn.pack(pady=10)

time_left = 60
def countdown():
   global  time_left
   if time_left>0:
    timer_label.config(text=f"Time is {time_left}sec")
    time_left -=1
    root.after(1000, countdown)
   else:
    timer_label.config(text=f"Time is over")
    entry.config(state="disabled")




def check_speed():

    end_time = time.time()
    total_time = end_time - start_time
    original_text = sentence.cget("text")
    typed_text = entry.get("1.0", tk.END).strip()

    original_text = original_text.translate(
    str.maketrans('', '', string.punctuation))

    typed_text = typed_text.translate(
    str.maketrans('', '', string.punctuation))

    original_words = original_text.lower().split()

    typed_words = typed_text.lower().split()
    
    total_words = len(original_words)
    written_words = len(typed_words)
    correct_words = 0

    wrong_words = 0

    for i in range(min(len(original_words), len(typed_words))):

        if original_words[i] == typed_words[i]:

            correct_words += 1

        else:

            wrong_words += 1

    wrong_words += abs(len(original_words) - len(typed_words))

    accuracy = round((correct_words / total_words) * 100, 2)

    speed = round(written_words / (total_time / 60))

    result.config(
        text=
        f"Speed: {speed} WPM\n"
        f"Total Words: {total_words}\n"
        f"Written Words: {written_words}\n"
        f"Correct Words: {correct_words}\n"
        f"Wrong Words: {wrong_words}\n"
        f"Accuracy: {accuracy}%"
    )

check_btn = tk.Button(
    root,
    bg="blue",
    fg="white",
    text="Check Speed",
    font=("Arial", 12),
    command=check_speed
)
check_btn.pack(pady=10)


def text_change():
    new_text = random.choice(texts)# to store multiple  line text
    sentence.config(text=new_text)#used to chang ethe exsting value
    entry.config(state="normal")
    entry.delete("1.0", tk.END)
    result.config(text="")

refresh_btn = tk.Button(
    root,
    text="Refresh Text",
    bg="blue",
    fg="white",
    font=("Arial", 12),
    command=text_change,
    
)
refresh_btn.pack(pady=10)

result = tk.Label(
    root,
    text="",
    font=("Arial", 14)
)
result.pack(pady=20)

timer_label= tk.Label(
    root,
    text="Time=60",
    font=("Arial",20,"bold"),
    bg="skyblue",
    fg="white"
)
timer_label.pack()

root.mainloop()