import tkinter

already_number=""
operation=""
list_of_numbers=[]
answer=0

window=tkinter.Tk()
window.config(bg="black")
window.title("Two number calculator")
window.minsize(100,450)
def one(number):
    global already_number
    already_number=already_number + number

    label.config(text=str(already_number),wraplength=300)

def fun(fun):
    global already_number,list_of_numbers,answer
    if fun == "AC":
        already_number=""
        label.config(text="")
        list_of_numbers=[]
        answer=0

    elif fun =="+/-":
        if answer != 0:
            answer=float(answer)
            answer=str(answer *-1)
            label.config(text=answer)
        elif already_number !="":
            already_number=float(already_number)
            already_number=str(already_number *-1)
            print(already_number)
            label.config(text=already_number)



    elif fun=="%":
        try:
            list_of_numbers[0]
        except:
            pass
        else:
            if operation == "+" or operation == "-":
                already_number = (float(already_number) / 100) * float(list_of_numbers[0])
                label.config(text=str(already_number))
            elif operation == "*" or operation == "/":
                already_number =(float(already_number)/100)
                label.config(text=str(already_number))


def oops(opera):
    global already_number
    global operation
    if already_number != "":
        operation = opera
        label.config(text="")
        list_of_numbers.append(already_number)
        already_number=""

def equal():
    global answer
    try :
        list_of_numbers[0]
    except:
        pass
    else:
        if operation == "+":
            answer=float(list_of_numbers[0]) + float(already_number)
        elif operation == "-":
            answer=float(list_of_numbers[0])-float(already_number)
        elif operation == "*":
            answer=float(list_of_numbers[0])*float(already_number)
        elif operation =="/":
            answer=float(list_of_numbers[0])/float(already_number)
            answer=round(answer)
        label.config(text=str(answer))

label=tkinter.Label(text="",fg="white",bg="black",font=("arial",30,"bold"))
label.grid(column=0,row=0,columnspan=4,pady=(50,0))
button1=tkinter.Button(text="AC",bg="grey",height=4,width=10,command=lambda : fun("AC") )
button1.grid(column=0,row=1)
button2=tkinter.Button(text="+/-",bg="grey",height=4,width=10,command=lambda :fun("+/-"))
button2.grid(column=1,row=1)
button3=tkinter.Button(text="%",bg="grey",height=4,width=10,command=lambda :fun("%"))
button3.grid(column=2,row=1)
button4=tkinter.Button(text="/",bg="orange",height=4,width=10,command=lambda :oops("/"))
button4.grid(column=3,row=1)


button5=tkinter.Button(text="7",height=4,width=10,command=lambda: one("7"))
button5.grid(column=0,row=2)
button6=tkinter.Button(text="8",height=4,width=10,command=lambda: one("8"))
button6.grid(column=1,row=2)
button7=tkinter.Button(text="9",height=4,width=10,command=lambda: one("9"))
button7.grid(column=2,row=2)
button8=tkinter.Button(text="x",bg="orange",height=4,width=10,command=lambda: oops("*"))
button8.grid(column=3,row=2)

button9=tkinter.Button(text="4",height=4,width=10,command=lambda: one("4"))
button9.grid(column=0,row=3)
button10=tkinter.Button(text="5",height=4,width=10,command=lambda: one("5"))
button10.grid(column=1,row=3)
button11=tkinter.Button(text="6",height=4,width=10,command=lambda: one("6"))
button11.grid(column=2,row=3)
button12=tkinter.Button(text="-",bg="orange",height=4,width=10,command=lambda: oops("-"))
button12.grid(column=3,row=3)


button13=tkinter.Button(text="1",height=4,width=10,command=lambda: one("1"))
button13.grid(column=0,row=4)
button14=tkinter.Button(text="2",height=4,width=10,command=lambda: one("2"))
button14.grid(column=1,row=4)
button15=tkinter.Button(text="3",height=4,width=10,command=lambda: one("3"))
button15.grid(column=2,row=4)
button16=tkinter.Button(text="+",bg="orange",height=4,width=10,command=lambda: oops("+"))
button16.grid(column=3,row=4)

button17=tkinter.Button(text="0",height=4,width=21,command=lambda : one("0"))
button17.grid(column=0,row=5,columnspan=2)
button18=tkinter.Button(text=".",height=4,width=10,command=lambda: one("."))
button18.grid(column=2,row=5)
button19=tkinter.Button(text="=",height=4,width=10,command=equal)
button19.grid(column=3,row=5)


window.mainloop()