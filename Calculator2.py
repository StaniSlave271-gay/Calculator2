import tkinter as tk
import math

def обчислити(вислів):
    константи = {
        "c": 299792458,
        "g": 9.81,
        "pi": math.pi,
        "e": math.e
    }
    try:
        for k, v in константи.items():
            вислів = вислів.replace(k, str(v))
        р=eval(вислів, {"__builtins__": None}, math.__dict__)
        return р
    except:
        return "Err"

def натиск(event):
    т = event.widget.cget("text")
    if т=="=":
        res = обчислити(рядок.get())
        рядок.set(res)
    elif т=="C":
        рядок.set("")
    else:
        рядок.set(рядок.get() + т)

вікно=tk.Tk()
вікно.title("Калькулятор")
вікно.geometry("340x460")
вікно.configure(bg="#262626")
вікно.resizable(False, False)

рядок=tk.StringVar()
ввід=tk.Entry(вікно, textvar=рядок, font="Arial 24", bg="#3a3a3a", fg="white", bd=0, justify="right")
ввід.pack(fill="x", ipadx=8, ipady=20, pady=10, padx=10)

кнопки=[
    ["7","8","9","/","sin"],
    ["4","5","6","*","cos"],
    ["1","2","3","-","tan"],
    ["0",".","C","+","sqrt"],
    ["("," )","pi","g","="]
]

for ряд in кнопки:
    фрейм=tk.Frame(вікно, bg="#262626")
    фрейм.pack(expand=True, fill="both")
    for текст in ряд:
        b=tk.Button(
            фрейм,
            text=текст,
            font="Arial 18",
            bg="#4d4d4d",
            fg="white",
            activebackground="#6b6b6b",
            activeforeground="white",
            relief="flat"
        )
        b.pack(side="left", expand=True, fill="both", padx=5, pady=5)
        b.bind("<Button-1>", натиск)

вікно.mainloop()
