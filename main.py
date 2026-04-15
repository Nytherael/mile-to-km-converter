from tkinter import *

# Functions
def convert_to_km():
    miles = float(user_input.get())
    kilometers = round(miles * 1.60934)
    km_data.config(text=f"{kilometers}")

window = Tk()
window.title("Mile to Kilometer Converter")
window.config(padx=20, pady=20)

# Entry Input
user_input = Entry(width=20)
user_input.grid(column=1, row=0)

# Labels
miles_label = Label(text="Miles")
miles_label.grid(column=2, row=0)

equal_to_label = Label(text="is equal to")
equal_to_label.grid(column=0, row=1)

km_data = Label(text="0")
km_data.grid(column=1, row=1)

km_label = Label(text="Km")
km_label.grid(column=2, row=1)

# Button
calculate = Button(text="Calculate", command=convert_to_km)
calculate.grid(column=1, row=2)

window.mainloop()
