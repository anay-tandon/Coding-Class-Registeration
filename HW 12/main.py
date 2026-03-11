from tkinter import *
import tkinter.ttk as ttk

window = Tk()
window.title("Student Registration Form")

window.configure(bg = "yellow")

title = Label(window, text = "Coding Class Registration", font = ("Arial", 20, "bold"), bg = "yellow")
caption = Label(window, text = "Select Your Class", font = ("Arial", 15, "italic"), bg = "yellow")

title.pack(side = TOP, pady = 10)
caption.pack(side = TOP, pady = 10)

# Comobox creation
thetext = StringVar()
options = ttk.Combobox(window, width = 15, textvariable = thetext)
options["values"]  = ("Python", "Game Development", "Web Development", "Data Science")
options.pack(side = TOP, pady = 10)

endval = StringVar()
caption2 = Label(window, text = "Select Batch Timing: ", font = ("Arial", 15, "italic"), bg = "yellow")
caption2.pack(side = TOP, pady = 10)

morning = Radiobutton(window, text = "Morning (10 AM)", variable = endval, value = "Morning")
afternoon = Radiobutton(window, text = "Evening (5 PM)", variable = endval, value = "Evening")

morning.pack(side = TOP, pady = 5)
afternoon.pack(side = TOP, pady = 5)

def enroll_now():
    label1.config(text = f"You have enrolled for {thetext.get()} class in the {endval.get()} batch.", fg = "green", bg = "yellow")

enroll = Button(window, text = "Enroll Now", font = ("Arial", 15, "bold"), bg = "blue", fg = "white", command = enroll_now)
enroll.pack(side = TOP, pady = 20)

label1 = Label(window, font = ("Arial", 15, "italic"), bg = "yellow")
label1.pack(side = BOTTOM, pady = 10)

window.mainloop()