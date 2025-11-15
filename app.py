import tkinter as tk
import math

def button_click(value):
    current = display_var.get()
    display_var.set(current + value)

def clear():
    display_var.set("")

def backspace():
    current = display_var.get()
    display_var.set(current[:-1])

def calculate():
    try:
        expression = display_var.get()
        
        # Replace symbols for Python eval()
        expression = expression.replace("√", "math.sqrt")
        expression = expression.replace("^", "**")

        result = str(eval(expression))
        display_var.set(result)
    except:
        display_var.set("Error")

def square():
    try:
        value = float(display_var.get())
        display_var.set(str(value ** 2))
    except:
        display_var.set("Error")

def squareroot():
    try:
        value = float(display_var.get())
        display_var.set(str(math.sqrt(value)))
    except:
        display_var.set("Error")

def reciprocal():
    try:
        value = float(display_var.get())
        display_var.set(str(1 / value))
    except:
        display_var.set("Error")

def plus_minus():
    try:
        value = float(display_var.get())
        display_var.set(str(-value))
    except:
        display_var.set("Error")


# Main window
root = tk.Tk()
root.title("Smartphone Calculator")
root.geometry("420x650")
root.minsize(370, 600)
root.resizable(True, True)

# Display area
display_var = tk.StringVar()
display = tk.Entry(root, textvariable=display_var, font=("Arial", 32),
                   bd=10, relief="sunken", justify="right")
display.pack(fill="x", padx=10, pady=20, ipady=20)

frame = tk.Frame(root)
frame.pack(expand=True, fill="both")

# All buttons with brackets & extra functions
buttons = [
    ("(", lambda: button_click("(")), 
    (")", lambda: button_click(")")), 
    ("√", squareroot), 
    ("x²", square),

    ("C", clear), 
    ("⌫", backspace), 
    ("1/x", reciprocal), 
    ("/", lambda: button_click("/")),

    ("7", lambda: button_click("7")), 
    ("8", lambda: button_click("8")), 
    ("9", lambda: button_click("9")), 
    ("*", lambda: button_click("*")),

    ("4", lambda: button_click("4")), 
    ("5", lambda: button_click("5")), 
    ("6", lambda: button_click("6")), 
    ("-", lambda: button_click("-")),

    ("1", lambda: button_click("1")), 
    ("2", lambda: button_click("2")), 
    ("3", lambda: button_click("3")), 
    ("+", lambda: button_click("+")),

    ("±", plus_minus),
    ("0", lambda: button_click("0")), 
    (".", lambda: button_click(".")),
    ("=", calculate)
]

# Create grid
row = 0
col = 0

for (text, command) in buttons:
    btn = tk.Button(frame, text=text, command=command,
                    font=("Arial", 22), bd=3, relief="raised")
    btn.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)
    col += 1

    if col > 3:
        col = 0
        row += 1

# Make grid fully resizable
for i in range(row + 1):
    frame.rowconfigure(i, weight=1)

for i in range(4):
    frame.columnconfigure(i, weight=1)

root.mainloop()