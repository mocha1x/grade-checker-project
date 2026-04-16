from tkinter import *
from tkinter import messagebox
from grade_checker import check_grade

def handle_check_grade():
    try:
        score=int(score_entry.get())
        result=check_grade(score)
        result_label.config(text=result)
    except ValueError:
        messagebox.showerror("Invalid input","Please enter a whole number between 0-100")

root=Tk()

root.title("Grade Checker") # Title for GUI
root.geometry("500x500") # size of window

score_label=Label(root,text="Enter your score: ")
score_label.pack()

score_entry=Entry(root)
score_entry.pack()

check_button=Button(root,text="Check Grade",command=handle_check_grade)
check_button.pack()

result_label=Label(root,text="")
result_label.pack()

root.mainloop()