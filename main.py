from tkinter import *

win = Tk()

win.geometry("200x200")
win.title("Events")

def keypress(event):
    print(event.char)
def mousebuttonpress(event):
    print("You pressed the button")
    print(event)

win.bind("<Key>",keypress)

button1 = Button(text="Click Me",fg="blue",relief=RAISED)
button1.bind("<Button1>",mousebuttonpress)

button1.pack()
win.mainloop()