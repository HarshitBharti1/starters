import tkinter as tk
from tkinter import messagebox

# Function to calculate product
def calculate_product():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        result = num1 * num2
        result_label.config(text=f"Product: {result}")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")

# Create window
window = tk.Tk()
window.title("Multiplication App")
window.geometry("300x200")

# Input 1
tk.Label(window, text="Enter first number").pack()
entry1 = tk.Entry(window)
entry1.pack()

# Input 2
tk.Label(window, text="Enter second number").pack()
entry2 = tk.Entry(window)
entry2.pack()

# Button
tk.Button(window, text="Multiply", command=calculate_product).pack(pady=10)

# Result label
result_label = tk.Label(window, text="Product: ")
result_label.pack()

# Run app
window.mainloop()