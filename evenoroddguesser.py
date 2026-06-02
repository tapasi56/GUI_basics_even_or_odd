from tkinter import *
import random
from tkinter import messagebox 

page = Tk()
page.geometry('500x500')
page.title("Even or Odd?")

def even_guess():
    num = random.randint(1, 100)
    if num % 2 == 0:
        messagebox.showinfo(" result : {}  You won!".format(num))
    else:
        messagebox.showinfo(" result : {}  You lose!".format(num))
def odd_guess():
    num = random.randint(1,100)
    if num % 2 != 0:
        messagebox.showinfo(" result : {}  You won!".format(num))
    else:
        messagebox.showinfo(" result : {}  You lose!".format(num))

num_choice = Label(page, text= "I have picked a number, Is it even or odd?")
num_choice.pack(side = "top")

even_btn = Button(page, text= "Even", bd = 5, bg = 'green', fg = "black", command= even_guess())
even_btn.pack(side = "left")

odd_btn = Button(page, text= "Odd", bd = 5, bg= "orange", fg = 'black', command= odd_guess())
odd_btn.pack(side = "right")

page.mainloop()



