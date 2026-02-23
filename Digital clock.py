import tkinter as tk
from time import strftime

root=tk.Tk()
root.geometry("500x500")
root.title("Digital Clock")
def time():
    string=strftime('%H:%M:%S %p \n %D')
    label.config(text=string)
    label.after(1000,time)
    
label = tk.Label(root, font=('caliber', 80, 'bold'), background='black', foreground='yellow', height=5)

label.pack(anchor='sw')

time()

root.mainloop()
