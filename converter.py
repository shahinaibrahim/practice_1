from tkinter import *


window1=Tk()
window1.title("Mile to KM converter")
window1.config(padx=20, pady=20)
#window1.geometry("200x200")
window1.configure(bg="#FAF9F6")
mile_label=Label(text="Miles")
mile_label.grid(row=0, column=0)

# Miles to KM converter
miles_entry = Entry(width=10)
miles_entry.grid(row=0, column=1)


KM_label=Label(text="KM")
KM_label.grid(row=1, column=2)

is_equal_label=Label(text="Equals to")
is_equal_label.grid(row=1, column=0)

KM_result_label=Label(text="0")
KM_result_label.grid(row=1, column=1)

def calculate():
    miles=float(miles_entry.get())
    Km=miles * 1.60934
    KM_result_label.config(text=f"{Km}")

calculate_button=Button(text="Calculate")
calculate_button.grid(row=4, column=1)
calculate_button.config(command=calculate)

# Celsius_to_fahrenheit_converter

celsius_label = Label(text="Celsius (°C)", bg="#FAF9F6")
celsius_label.grid(row=6, column=0)

celsius_entry = Entry(width=10)
celsius_entry.grid(row=6, column=1)

temp_equal_label = Label(text="Equals to", bg="#FAF9F6")
temp_equal_label.grid(row=10, column=0)

fahrenheit_result_label = Label(text="32.0", bg="#FAF9F6")
fahrenheit_result_label.grid(row=10, column=1)

fahrenheit_label = Label(text="Fahrenheit (°F)", bg="#FAF9F6")
fahrenheit_label.grid(row=10, column=2)


def calculate_temp():
  celsius = float(celsius_entry.get())
  fahrenheit = round((celsius * 9 / 5) + 32, 2)
  fahrenheit_result_label.config(text=f"{fahrenheit}")


temp_button = Button(text="Calculate Temp", command=calculate_temp)
temp_button.grid(row=11, column=1)




window1.mainloop()

