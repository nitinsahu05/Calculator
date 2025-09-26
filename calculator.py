import tkinter

buttons_values = [
    ["AC", "+/-", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="],
]

right_symbols = ["/", "*", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(buttons_values)  # 5
column_count = len(buttons_values[0])  # 4

color_light_gray = "#d4d4d2"
color_black = "#1c1c1c"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "#FFFFFF"

# Window setup
window = tkinter.Tk()
window.title("Calculator")
window.resizable(False, False)

frame = tkinter.Frame(window)
label = tkinter.Label(
    frame,
    text="0",
    font=("Arial", 45),
    bg=color_black,
    fg=color_white,
    anchor="e",
    width=column_count ,
)
label.grid(row=0, column=0, columnspan=column_count, sticky="we")

# Variables
A = ""
operator = None
reset_next = False


def button_click(value):
    global A, operator, reset_next

    if value in right_symbols:  # +, -, *, /, =
        if value == "=":
            try:
                expression = label["text"]
                result = str(eval(expression))
                label.config(text=result)
                A = result
            except Exception:
                label.config(text="Error")
                A = ""
            reset_next = True
        else:  # store operator
            A = label["text"]
            operator = value
            label.config(text=A + operator)
            reset_next = False

    elif value in top_symbols:  # AC, +/-, %
        if value == "AC":
            label.config(text="0")
            A = ""
            operator = None
        elif value == "+/-":
            current = label["text"]
            if current.startswith("-"):
                label.config(text=current[1:])
            else:
                label.config(text="-" + current)
        elif value == "%":
            try:
                current = float(label["text"])
                label.config(text=str(current / 100))
            except:
                label.config(text="Error")

    elif value == "√":  # Square root
        try:
            current = float(label["text"])
            label.config(text=str(current ** 0.5))
        except:
            label.config(text="Error")

    else:  # digits and dot
        if reset_next:
            label.config(text=value)
            reset_next = False
        else:
            if label["text"] == "0" and value != ".":
                label.config(text=value)
            else:
                label.config(text=label["text"] + value)


# Buttons creation
for row in range(row_count):
    for column in range(column_count):
        value = buttons_values[row][column]
        button = tkinter.Button(
            frame,
            text=value,
            font=("Arial", 35),
            width=column_count - 1,
            height=1,
            command=lambda value=value: button_click(value),
        )

        if value in top_symbols:
            button.config(fg=color_black, bg=color_light_gray)
        elif value in right_symbols or value == "√":
            button.config(fg=color_white, bg=color_orange)
        else:
            button.config(fg=color_white, bg=color_dark_gray)

        button.grid(row=row + 1, column=column)

frame.pack()

# Center the window
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width / 2) - (window_width / 2))
window_y = int((screen_height / 2) - (window_height / 2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop()
