import tkinter as tk
from tkinter import ttk, messagebox
import math
import ast
import operator

# ================= MAIN WINDOW =================

root = tk.Tk()
root.title("All-in-One Advanced Calculator")
root.geometry("1100x720")
root.minsize(900, 600)
root.configure(bg="#101827")

BG = "#101827"
SIDEBAR = "#172438"
PANEL = "#1e2d42"
BLUE = "#4b7bbf"
GREEN = "#1816a0"
WHITE = "#ffffff"
MUTED = "#aab8ca"


style = ttk.Style()
style.theme_use("clam")
style.configure(
    "TCombobox",
    fieldbackground="#eaf0f8",
    background="#eaf0f8",
    foreground="#172438"
)

# ================= LAYOUT =================

sidebar = tk.Frame(root, bg=SIDEBAR, width=235)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

main = tk.Frame(root, bg=BG)
main.pack(side="right", fill="both", expand=True)

content = tk.Frame(main, bg=BG)
content.pack(fill="both", expand=True, padx=25, pady=20)

tk.Label(
    sidebar,
    text="⚡ SMART CALC",
    font=("Arial", 21, "bold"),
    fg=WHITE,
    bg=SIDEBAR
).pack(pady=(30, 8))

tk.Label(
    sidebar,
    text="ALL-IN-ONE CALCULATOR",
    font=("Arial", 9),
    fg=MUTED,
    bg=SIDEBAR
).pack(pady=(0, 30))

# ================= COMMON FUNCTIONS =================

def clear_content():
    for widget in content.winfo_children():
        widget.destroy()


def heading(title, subtitle):
    tk.Label(
        content,
        text=title,
        font=("Arial", 25, "bold"),
        fg=WHITE,
        bg=BG
    ).pack(anchor="w", pady=(0, 5))

    tk.Label(
        content,
        text=subtitle,
        font=("Arial", 11),
        fg=MUTED,
        bg=BG
    ).pack(anchor="w", pady=(0, 22))


def card():
    box = tk.Frame(content, bg=PANEL, padx=25, pady=22)
    box.pack(fill="x", anchor="n")
    return box


def add_field(parent, label, default=""):
    tk.Label(
        parent,
        text=label,
        font=("Arial", 11, "bold"),
        fg=WHITE,
        bg=PANEL
    ).pack(anchor="w", pady=(9, 5))

    entry = tk.Entry(
        parent,
        font=("Arial", 13),
        bg="#eaf0f8",
        fg="#172438",
        relief="flat",
        insertbackground="#172438"
    )
    entry.pack(fill="x", ipady=8)

    if default != "":
        entry.insert(0, str(default))

    return entry


def add_result(parent):
    result = tk.Label(
        parent,
        text="Result will appear here",
        font=("Arial", 13, "bold"),
        fg="#5ee6bb",
        bg=PANEL,
        wraplength=650,
        justify="left"
    )
    result.pack(anchor="w", pady=20)
    return result


def add_button(parent, text, command):
    tk.Button(
        parent,
        text=text,
        command=command,
        font=("Arial", 11, "bold"),
        bg=BLUE,
        fg=WHITE,
        activebackground="#1b5eb8",
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        padx=20,
        pady=10
    ).pack(anchor="w", pady=12)


def number(entry, name):
    value = float(entry.get())
    if not math.isfinite(value):
        raise ValueError(name + " must be a valid number")
    return value

# ================= DASHBOARD =================

def show_dashboard():
    clear_content()
    heading(
        "Welcome to Smart Calculator",
        "Your complete scientific, health and business calculator"
    )

    cards = [
        ("01", "Scientific Calculator", "Advanced mathematical calculations"),
        ("02", "GST Calculator", "Goods and Services Tax"),
        ("03", "EMI Calculator", "Monthly loan instalments"),
        ("04", "Profit & Loss", "Business calculations"),
        ("05", "Discount Calculator", "Sale price and savings")
    ]

    grid = tk.Frame(content, bg=BG)
    grid.pack(fill="both", expand=True)

    for i, (no, title, desc) in enumerate(cards):
        box = tk.Frame(
            grid,
            bg=PANEL,
            padx=15,
            pady=14,
            highlightbackground="#30445e",
            highlightthickness=1
        )
        box.grid(
            row=i // 3,
            column=i % 3,
            padx=7,
            pady=7,
            sticky="nsew"
        )

        tk.Label(
            box, text=no, bg=PANEL, fg="#5ee6bb",
            font=("Arial", 11, "bold")
        ).pack(anchor="w")

        tk.Label(
            box, text=title, bg=PANEL, fg=WHITE,
            font=("Arial", 13, "bold")
        ).pack(anchor="w", pady=7)

        tk.Label(
            box, text=desc, bg=PANEL, fg=MUTED,
            font=("Arial", 9), wraplength=190
        ).pack(anchor="w")

        tk.Button(
            box,
            text="OPEN →",
            bg=BLUE,
            fg=WHITE,
            relief="flat",
            cursor="hand2",
            command=lambda t=title: pages[t]()
        ).pack(anchor="w", pady=(12, 0))

    for i in range(3):
        grid.grid_columnconfigure(i, weight=1)
    for i in range(2):
        grid.grid_rowconfigure(i, weight=1)

        # ================= GST CALCULATOR =================

def gst_page():
    clear_content()
    heading("GST Calculator", "Calculate GST and total price")
    box = card()

    price = add_field(box, "Original Amount (₹)")

    tk.Label(
        box, text="GST Rate (%)", bg=PANEL, fg=WHITE
    ).pack(anchor="w", pady=(10, 5))

    rate = ttk.Combobox(
        box, values=["0", "5", "12", "18", "28"],
        state="readonly"
    )
    rate.set("18")
    rate.pack(fill="x", ipady=5)

    tk.Label(
        box, text="Calculation Type", bg=PANEL, fg=WHITE
    ).pack(anchor="w", pady=(10, 5))

    mode = ttk.Combobox(
        box, values=["Add GST", "Remove GST"],
        state="readonly"
    )
    mode.current(0)
    mode.pack(fill="x", ipady=5)

    result = add_result(box)

    def calculate():
        try:
            amount = number(price, "Amount")
            gst = float(rate.get())

            if amount < 0:
                raise ValueError("Amount cannot be negative")

            if mode.get() == "Add GST":
                tax = amount * gst / 100
                total = amount + tax
                base = amount
            else:
                base = amount / (1 + gst/100)
                tax = amount - base
                total = amount

            result.config(
                text=f"Original amount: ₹{base:.2f}\n"
                     f"GST amount: ₹{tax:.2f}\n"
                     f"Final amount: ₹{total:.2f}"
            )
        except Exception as e:
            messagebox.showerror("Input Error", str(e))

    add_button(box, "CALCULATE GST", calculate)


# ================= EMI CALCULATOR =================

def emi_page():
    clear_content()
    heading("EMI Calculator", "Calculate your monthly loan payment")
    box = card()

    principal = add_field(box, "Loan Amount (₹)")
    rate = add_field(box, "Annual Interest Rate (%)")
    years = add_field(box, "Loan Duration (Years)")
    result = add_result(box)

    def calculate():
        try:
            p = number(principal, "Loan amount")
            annual = number(rate, "Interest rate")
            y = number(years, "Duration")

            if p <= 0 or annual < 0 or y <= 0:
                raise ValueError(
                    "Loan and duration must be positive; rate cannot be negative"
                )

            n = y * 12
            r = annual / 1200

            if r == 0:
                emi = p / n
            else:
                emi = p * r * (1+r)**n / ((1+r)**n - 1)

            total = emi * n
            interest = total - p

            result.config(
                text=f"Monthly EMI: ₹{emi:,.2f}\n"
                     f"Total Interest: ₹{interest:,.2f}\n"
                     f"Total Payment: ₹{total:,.2f}"
            )
        except Exception as e:
            messagebox.showerror("Input Error", str(e))

    add_button(box, "CALCULATE EMI", calculate)


# ================= PROFIT AND LOSS =================

def profit_page():
    clear_content()
    heading("Profit & Loss Calculator", "Calculate business profit or loss")
    box = card()

    cost = add_field(box, "Cost Price (₹)")
    selling = add_field(box, "Selling Price (₹)")
    result = add_result(box)

    def calculate():
        try:
            cp = number(cost, "Cost price")
            sp = number(selling, "Selling price")

            if cp <= 0 or sp < 0:
                raise ValueError("Cost must be positive and selling price cannot be negative")

            difference = sp - cp

            if difference > 0:
                percentage = difference / cp * 100
                text = f"PROFIT: ₹{difference:.2f}\nProfit Percentage: {percentage:.2f}%"
            elif difference < 0:
                percentage = abs(difference) / cp * 100
                text = f"LOSS: ₹{abs(difference):.2f}\nLoss Percentage: {percentage:.2f}%"
            else:
                text = "NO PROFIT, NO LOSS"

            result.config(text=text)
        except Exception as e:
            messagebox.showerror("Input Error", str(e))

    add_button(box, "CALCULATE PROFIT / LOSS", calculate)


# ================= DISCOUNT CALCULATOR =================

def discount_page():
    clear_content()
    heading("Discount Calculator", "Calculate sale price and savings")
    box = card()

    price = add_field(box, "Original Price (₹)")
    discount = add_field(box, "Discount Percentage (%)")
    result = add_result(box)

    def calculate():
        try:
            p = number(price, "Price")
            d = number(discount, "Discount")

            if p < 0 or d < 0 or d > 100:
                raise ValueError("Price must be non-negative and discount must be 0–100")

            savings = p * d / 100
            final = p - savings

            result.config(
                text=f"Original Price: ₹{p:.2f}\n"
                     f"Discount: ₹{savings:.2f}\n"
                     f"Final Sale Price: ₹{final:.2f}"
            )
        except Exception as e:
            messagebox.showerror("Input Error", str(e))

    add_button(box, "CALCULATE DISCOUNT", calculate)


# ================= SAFE SCIENTIFIC CALCULATOR =================

binary_ops = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod
}

unary_ops = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg
}

def safe_eval(expression):
    functions = {
        "sqrt": math.sqrt,
        "sin": lambda x: math.sin(math.radians(x)),
        "cos": lambda x: math.cos(math.radians(x)),
        "tan": lambda x: math.tan(math.radians(x)),
        "log": math.log10,
        "ln": math.log,
        "factorial": math.factorial,
        "abs": abs
    }

    constants = {"pi": math.pi, "e": math.e}

    def evaluate(node):
        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.Name):
            if node.id in constants:
                return constants[node.id]
            raise ValueError("Unknown name")

        if isinstance(node, ast.BinOp) and type(node.op) in binary_ops:
            left = evaluate(node.left)
            right = evaluate(node.right)

            if isinstance(node.op, ast.Pow) and abs(right) > 1000:
                raise ValueError("Exponent is too large")

            return binary_ops[type(node.op)](left, right)

        if isinstance(node, ast.UnaryOp) and type(node.op) in unary_ops:
            return unary_ops[type(node.op)](evaluate(node.operand))

        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name):
                raise ValueError("Invalid function")
            if node.func.id not in functions or len(node.args) != 1 or node.keywords:
                raise ValueError("Invalid function")
            return functions[node.func.id](evaluate(node.args[0]))

        raise ValueError("Invalid expression")

    tree = ast.parse(expression, mode="eval")
    result = evaluate(tree)

    if isinstance(result, complex) or not math.isfinite(result):
        raise ValueError("Invalid result")

    return result


def scientific_page():
    clear_content()
    heading("Scientific Calculator", "Advanced mathematical calculations")

    box = card()

    display = tk.Entry(
        box,
        font=("Arial", 24),
        bg="#eaf0f8",
        fg="#172438",
        justify="right",
        relief="flat"
    )
    display.pack(fill="x", ipady=15, pady=(0, 15))

    def press(value):
        display.insert(tk.END, value)

    def clear():
        display.delete(0, tk.END)

    def backspace():
        current = display.get()
        display.delete(0, tk.END)
        display.insert(0, current[:-1])

    def calculate():
        try:
            expression = display.get().replace("^", "**")
            answer = safe_eval(expression)
            display.delete(0, tk.END)
            display.insert(0, str(answer))
        except Exception:
            messagebox.showerror(
                "Calculation Error",
                "Invalid calculation. Please check your expression."
            )

    buttons = [
        ["C", "DEL", "(", ")", "/"],
        ["7", "8", "9", "*", "sqrt("],
        ["4", "5", "6", "-", "^"],
        ["1", "2", "3", "+", "%"],
        ["0", ".", "pi", "e", "="],
        ["sin(", "cos(", "tan(", "log(", "ln("],
        ["factorial(", "abs(", "00", "Ans", "EXIT"]
    ]

    last_answer = [0]

    def click(value):
        if value == "C":
            clear()
        elif value == "DEL":
            backspace()
        elif value == "=":
            try:
                calculate()
                last_answer[0] = safe_eval(
                    display.get().replace("^", "**")
                )
            except Exception:
                pass
        elif value == "EXIT":
            show_dashboard()
        elif value == "%":
            press("/100")
        elif value == "Ans":
            press(str(last_answer[0]))
        else:
            press(value)

    grid = tk.Frame(box, bg=PANEL)
    grid.pack(fill="x")

    for r, row in enumerate(buttons):
        for c, value in enumerate(row):
            color = BLUE
            if value in ["C", "DEL", "EXIT"]:
                color = "#d94d5c"
            elif value == "=":
                color = GREEN
            elif value in ["+", "-", "*", "/", "^", "%"]:
                color = "#bd7d24"

            tk.Button(
                grid,
                text=value,
                font=("Arial", 11, "bold"),
                bg=color,
                fg=WHITE,
                relief="flat",
                command=lambda v=value: click(v),
                cursor="hand2"
            ).grid(
                row=r, column=c,
                padx=3, pady=4,
                sticky="nsew",
                ipadx=3, ipady=10
            )

    for i in range(5):
        grid.grid_columnconfigure(i, weight=1)


# ================= NAVIGATION =================

pages = {
    "Scientific Calculator": scientific_page,
    "GST Calculator": gst_page,
    "EMI Calculator": emi_page,
    "Profit & Loss": profit_page,
    "Discount Calculator": discount_page
}

navigation = [
    ("🏠  Dashboard", show_dashboard),
    ("🧮  Scientific", scientific_page),
    ("₹  GST Calculator", gst_page),
    ("🏦  EMI Calculator", emi_page),
    ("📈  Profit & Loss", profit_page),
    ("🏷  Discount", discount_page)
]

for label, command in navigation:
    tk.Button(
        sidebar,
        text=label,
        command=command,
        bg=SIDEBAR,
        fg=WHITE,
        activebackground=BLUE,
        activeforeground=WHITE,
        font=("Arial", 11),
        relief="flat",
        anchor="w",
        padx=18,
        pady=11,
        cursor="hand2"
    ).pack(fill="x", padx=8, pady=2)

tk.Label(
    sidebar,
    text="Version 1.0 | Python Tkinter",
    bg=SIDEBAR,
    fg=MUTED,
    font=("Arial", 8)
).pack(side="bottom", pady=18)

# Start application
show_dashboard()
root.mainloop()
            
            