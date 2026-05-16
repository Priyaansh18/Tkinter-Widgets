from  tkinter import *

root = Tk()
root.title('main')
root.geometry('400x300')

def topwin():
    top = Toplevel()
    top.geometry('200x200')
    top.title('top level')

    l2 = Label(top, text="This is a top level window")
    l2.pack()
    top.mainloop()

l= Label(root, text="This is the main window")
Btn =Button(root, text="click here to open top level window", command=topwin)
l.pack()
Btn.pack()
root.mainloop()