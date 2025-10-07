from tkinter import *
from tkinter import messagebox


def on_enter_1(e):
    win_entry.config(bg="white",fg="black",cursor="hand2")
def on_leave1(e):
    win_entry.config(bg="blue",fg="white",cursor="arrow")

def on_enter_2(e):
    win_del.config(bg="brown",fg="white",cursor="hand2")
def on_leave_2(e):
    win_del.config(bg="orange",fg="white",cursor="arrow")

def on_enter_3(e):
    win_close.config(bg="yellow",fg="white",cursor="hand2")
def on_leave3(e):
    win_close.config(bg="green",fg="white",cursor="arrow")
    

def delete():
    vazn_entry.delete(0,END)
    ghad_entry.delete(0,END)

def close():
    win.destroy()




def click():
    try:
        vazn = float(vazn_entry.get())
        ghad = float(ghad_entry.get())
        bmi = vazn / (ghad ** 2)
        
        if bmi < 18.5:
            natije = "kambod vazn"
        if bmi > 18.5 and bmi < 24.5:
            natije = "vazn salem"
        if bmi > 25 and bmi < 30:
            natije = "ezafeh vazn"
        if bmi > 30 and bmi < 35:
            natije = "chaghi 1"
        if bmi > 35 and bmi < 40:
            natije = "chaghi 2"
        if bmi > 40:
            natije = "chaghi 3"
        
        
        new = Toplevel(win)
        new.title("khoroji")
        new.geometry("250x260")
        new.resizable(False,False)
        new.config(background="white")
        
        
        
        new_lable = Label(new,font=("arial",18),width=22,text=natije,bg="black",fg="white")
        new_lable.pack(padx=10,pady=14)
        
        new_btn = Button(new,font=("arial",19),text="close",width=22,border=10,command=new.destroy,bg="red",fg="white")
        new_btn.pack(padx=10,pady=14)
    
    except ValueError():
        messagebox.showinfo("please enter your number")
        win.destroy()






win = Tk()
win.title("BMI")
win.geometry("700x700")
win.resizable(False,False)
win.config(background="black")




win_lable = Label(win,text="BMI",width=22,font=("arial",22),border=10,fg="blue")
win_lable.pack(padx=10,pady=10)

vazn_lable = Label(win,text="vazn",font=("arial",22),width='22',fg="yellow")
vazn_lable.pack(padx=14,pady=14)

vazn_entry = Entry(win,bg="blue",fg="white",width=22,font=("arial",17),justify=CENTER)
vazn_entry.pack(padx=10,pady=14)

ghad_lable = Label(win,text="ghad",font=("arial",17),width='22',fg="blue")
ghad_lable.pack(padx=14,pady=14)

ghad_entry = Entry(win,bg="blue",fg="white",width=22,font=("arial",17),justify=CENTER)
ghad_entry.pack(padx=10,pady=14)


win_entry = Button(win,text="Enter",width=20,font=("arial",17),border=10,bg="blue",fg="white",command=click)
win_entry.pack(padx=10,pady=10)

win_del = Button(win,text="delete",width=20,font=("arial",17),border=10,bg="orange",fg="white",command=delete)
win_del.pack(padx=10,pady=10)

win_close = Button(win,text="close",width=20,font=("arial",17),border=10,bg="green",fg="white",command=close)
win_close.pack(padx=10,pady=10)


win_entry.bind("<Enter>",on_enter_1)
win_entry.bind("<Leave>",on_leave1)

win_del.bind("<Enter>",on_enter_2)
win_del.bind("<Leave>",on_leave_2)

win_close.bind("<Enter>",on_enter_3)
win_close.bind("<Leave>",on_leave3)




win.mainloop()
