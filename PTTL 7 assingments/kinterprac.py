import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Practice")
root.geometry("1920x1080")
root.option_add("*Font", "Arial 14")

def submit():
    name = entry_name.get()
    email = entry_email.get()

    result_text = f"Name : {name}\n Email :{email}"
    result_label.config(text =result_text)

    entry_name.delete(0, 'end')
    entry_email.delete(0, 'end')




label_name = tk.Label(root,text="NAME")
label_name.grid(row=0,column=0,padx=10,pady=10)

entry_name = tk.Entry(root,width=40)
entry_name.grid(row=0,column=1,padx=10,pady=10)

label_email = tk.Label(root,text="Email")
label_email.grid(row=1,column=0,padx=10,pady=10)

entry_email = tk.Entry(root,width=40)
entry_email.grid(row=1,column=1,padx=10,pady=10)

submit_button = tk.Button(root,text="Submit",command= submit)
submit_button.grid(row=2,column=1,padx=10,pady=20)


result_label = tk.Label(root,text="")
result_label.grid(row=3,column=0,padx=10,pady=10)




root.mainloop()