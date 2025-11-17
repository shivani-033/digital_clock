import tkinter as tk
from time import strftime
root = tk.Tk()
root.title("DIGITAL CLOCK")
root.geometry("300x300")
def time():
    current_time = strftime("%H:%M:%S")
    label.config(text = current_time,height=10,width =30 )
    label.after(1000,time)

label = tk.Label(root,text ="bold" ,background="black" ,height=30,width = 50,foreground="red")
label.pack()
time()
root.mainloop()


