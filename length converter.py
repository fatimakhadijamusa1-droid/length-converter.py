from tkinter import *

# Create main window
window = Tk()
window.title("Inches to Centimeters Converter")
window.geometry("350x200")
window.config(bg="lightblue")

# Function to convert inches to centimeters
def convert():
    try:
        inches = float(entry.get())
        centimeters = inches * 2.54
        result_label.config(text=f"Length in Centimeters: {centimeters:.2f} cm")
    except ValueError:
        result_label.config(text="Please enter a valid number!")

# Heading Label
heading = Label(window, text="Inches to Centimeters", 
                font=("Arial", 14, "bold"), bg="lightblue")
heading.pack(pady=10)

# Input Label
input_label = Label(window, text="Enter length in inches:", 
                    bg="lightblue", font=("Arial", 10))
input_label.pack()

# Entry Box
entry = Entry(window, width=20)
entry.pack(pady=5)

# Convert Button
convert_button = Button(window, text="Convert", command=convert)
convert_button.pack(pady=10)

# Result Label
result_label = Label(window, text="", bg="lightblue", font=("Arial", 10, "bold"))
result_label.pack()

# Run the application
window.mainloop()