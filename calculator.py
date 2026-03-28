import tkinter as tk

def click(event):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current + str(event.widget["text"]))

def clear():
    entry.delete(0, tk.END)

def equal():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")

entry = tk.Entry(root, font=("Arial",20), bd=10, relief=tk.RIDGE, justify="right")
entry.pack(fill=tk.BOTH, ipadx=8)

buttons = [
'7','8','9','/',
'4','5','6','*',
'1','2','3','-',
'0','.','=','+'
]

frame = tk.Frame(root)
frame.pack()

row = 0
col = 0

for button in buttons:
    btn = tk.Button(frame, text=button, font=("Arial",15), width=5, height=2)
    btn.grid(row=row, column=col)

    if button == "=":
        btn.config(command=equal)
    else:
        btn.bind("<Button-1>", click)

    col += 1
    if col > 3:
        col = 0
        row += 1

clear_btn = tk.Button(root, text="Clear", font=("Arial",15), command=clear)
clear_btn.pack(fill=tk.BOTH)

root.mainloop()