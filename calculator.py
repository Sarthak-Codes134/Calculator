import tkinter as tk

def click(value):
    current = display.get()
    if value == "C":
        display.delete(0, tk.END)
    elif value == "=":
        try:
            result = eval(current.replace("÷", "/").replace("×", "*").replace("%", "/100"))
            display.delete(0, tk.END)
            display.insert(0, str(result))
        except:
            display.delete(0, tk.END)
            display.insert(0, "Error")
    elif value == "+/-":
        try:
            num = float(current)
            display.delete(0, tk.END)
            display.insert(0, str(-num))
        except:
            pass
    elif value == "()":
        display.insert(tk.END, "(")
    else:
        display.insert(tk.END, value)

root = tk.Tk()
root.title("Calculator")
root.configure(bg="black")
root.geometry("320x500")

display = tk.Entry(root, font=("Arial", 30), bg="black", fg="white", borderwidth=0, justify="right")
display.pack(fill="both", padx=10, pady=20, ipady=20)

buttons = [
    ["C", "()", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["+/-", "0", ".", "="]
]

for row in buttons:
    frame = tk.Frame(root, bg="black")
    frame.pack(expand=True, fill="both")
    for b in row:
        if b == "=":
            color = "green"
            fg = "white"
        elif b in ["÷", "×", "-", "+"]:
            color = "grey"
            fg = "black"
        else:
            color = "#222222"
            fg = "white"
        btn = tk.Button(frame, text=b, font=("Arial", 20), bg=color, fg=fg, borderwidth=0, command=lambda v=b: click(v))
        btn.pack(side="left", expand=True, fill="both", padx=3, pady=3)

root.mainloop()
