from tkinter import *

window = Tk()
window.title('My First GUI Program')
window.minsize(width=250, height=100)
window.config(padx=20,pady=20)

#Label

is_equal_label = Label(font=('Arial', 22))

is_equal_label.config(text='is equal to',pady=20,padx=20)
is_equal_label.grid(column=0, row=1)

converted_label = Label(font=('Arial',22))
converted_label.grid(column=1,row=1)
converted_label.config(padx=20,pady=20)

miles_label = Label(font=('Arial',22))
miles_label.grid(column=2,row=0)
miles_label.config(text='Miles',pady=20,padx=20)

km_label = Label(font=('Arial',22))
km_label.grid(column=2,row=1)
km_label.config(text='Km',padx=20,pady=20)

def convert_mile_km():
    km_converted_2_miles = round(int(input.get()) * 1.60934,2)
    converted_label.config(text=km_converted_2_miles)
    input.delete(0,END)



#Button
button = Button(text='Calculate',command=convert_mile_km)
button.grid(column=1,row=2)


#Entry

input = Entry(width=10)
input.grid(column=1,row=0)
input.focus()







window.mainloop()