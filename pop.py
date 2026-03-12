from tkinter import Tk, Button, messagebox

def Uncommon():
    messagebox.showinfo("Message", "Hi,Brenda you are an Uncommon student")

root = Tk()
root.title("Popup Message Example")
root.geometry("300x200")

Button(root, text="Click Hie Brenda", command=Uncommon).pack()

root.mainloop()
