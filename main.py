from tkinter import *
import tkinter.messagebox 
import random
root = Tk()
root.geometry("650x400")
root.title("Number Guessing Activity")

def greet():
    name= questionentry.get()
    tkinter.messagebox.showinfo("Greeting","Well " +name+", I am thinking of a number between 1 and 20")

number = random.randint(1,20)
def guessnumber():
    guess= int(askentry.get())
    if guess > number:
        tkinter.messagebox.showinfo("Issue","The number you have guessed is too high")
    elif guess < number:
        tkinter.messagebox.showinfo("Issue","The number you have chosen is too low")
    elif guess == number:
        tkinter.messagebox.showinfo("Issue","Congrats! You guessed the number right")

    

titlelabel=Label(root,text="Welcome To My Game!")
titlelabel.place(x=275,y=20)

questionlabel=Label(root,text="What's your name")
questionlabel.place(x=20,y=100)

questionentry=Entry(root,width=20)
questionentry.place(x=20,y=130)

button1=Button(root,text="OK",fg="black",bg="grey",command=greet)
button1.place(x=210,y=130)

asklabel=Label(root,text="Take a Guess:")
asklabel.place(x=20,y=200)

askentry=Entry(root,width=20)
askentry.place(x=110,y=200)

guessbutton=Button(root,text="Guess",fg="black",bg="grey",command=guessnumber)
guessbutton.place(x=280,y=200)

root.mainloop()