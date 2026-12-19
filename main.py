from tkinter import *


window1=Tk()
window1.title("Mile to KM converter")
window1.config(padx=20, pady=20)
window1.geometry("200x200")
window1.configure(bg="#FAF9F6")

mile_label=Label(text="Miles")
mile_label.grid(row=0, column=2)

miles_entry = Entry(width=10)
miles_entry.grid(row=0, column=4)


KM_label=Label(text="KM")
KM_label.grid(row=1, column=5)

is_equal_label=Label(text="Equals to")
is_equal_label.grid(row=1, column=2)

KM_result_label=Label(text="0")
KM_result_label.grid(row=1, column=4)

def calculate():
    miles=float(miles_entry.get())
    Km=miles * 1.60934
    KM_result_label.config(text=f"{Km}")

calculate_button=Button(text="Calculate")
calculate_button.grid(row=4, column=4)
calculate_button.config(command=calculate)




window1.mainloop()

