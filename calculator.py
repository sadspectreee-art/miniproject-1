from tkinter import *

window  = Tk()
window.geometry("317x500")
window.resizable(False,False)
window.title("Calculator")
window.iconbitmap("favicon.ico")
window.config(bg="grey")

text1= Label(window,
             text="Standard",
             font = ("Arial", 20, "bold"),
             fg = "black",
             bg = "grey"
             )
text1.pack(anchor="w", padx = 27, pady = 10)

entry = Entry(window,
              width=200,
              font=("Arial", 40, "bold"),
              bg = "grey",
              fg = "black"
              )
entry.pack(anchor="w", padx=30 , pady = 6)

frame_buttons = Frame(window, bg = "grey")
frame_buttons.pack(anchor="w", padx = 5, pady = 0)

btn1 = Button(frame_buttons,
              text = "%",
              width = 9,
              height = 3,
              bg = 'white')

btn1.grid(row = 0, column = 0, padx = 2, pady = 2)

btn2 = Button(frame_buttons,
              text = "CE",
              width = 9,
              height = 3,
              bg = 'white')

btn2.grid(row = 0, column = 1, padx = 2, pady = 2)

btn3 = Button(frame_buttons,
              text = "C",
              width = 9,
              height = 3,
              bg = 'white')

btn3.grid(row = 0, column = 2, padx = 2, pady = 2)

btn4 = Button(frame_buttons,
              text = "<",
              width = 9,
              height = 3,
              bg = 'white')

btn4.grid(row = 0, column = 3, padx = 2, pady = 2)

btn5 = Button(frame_buttons,
              text = "1/x",
              width = 9,
              height = 3,
              bg = 'white')

btn5.grid(row = 2, column = 0, padx = 2, pady = 2)

btn6 = Button(frame_buttons,
              text = "x/2",
              width = 9,
              height = 3,
              bg = 'white')

btn6.grid(row = 2, column = 1, padx = 2, pady = 2)

btn7 = Button(frame_buttons,
              text = "2x2",
              width = 9,
              height = 3,
              bg = 'white')

btn7.grid(row = 2, column = 2, padx = 2, pady = 2)

btn8 = Button(frame_buttons,
              text = ":",
              width = 9,
              height = 3,
              bg = 'white')

btn8.grid(row = 2, column = 3, padx = 2, pady = 2)

btn9 = Button(frame_buttons,
              text = "7",
              width = 9,
              height = 3,
              bg = 'white')

btn9.grid(row = 3, column = 0, padx = 2, pady = 2)

btn10 = Button(frame_buttons,
              text = "8",
              width = 9,
              height = 3,
              bg = 'white')

btn10.grid(row = 3, column = 1, padx = 2, pady = 2)

btn11 = Button(frame_buttons,
              text = "9",
              width = 9,
              height = 3,
              bg = 'white')

btn11.grid(row = 3, column = 2, padx = 2, pady = 2)

btn12 = Button(frame_buttons,
              text = "X",
              width = 9,
              height = 3,
              bg = 'white')

btn12.grid(row = 3, column = 3, padx = 2, pady = 2)

btn13 = Button(frame_buttons,
              text = "4",
              width = 9,
              height = 3,
              bg = 'white')

btn13.grid(row = 4, column = 0, padx = 2, pady = 2)

btn14 = Button(frame_buttons,
              text = "5",
              width = 9,
              height = 3,
              bg = 'white')

btn14.grid(row = 4, column = 1, padx = 2, pady = 2)

btn15 = Button(frame_buttons,
              text = "6",
              width = 9,
              height = 3,
              bg = 'white')

btn15.grid(row = 4, column = 2, padx = 2, pady = 2)

btn16 = Button(frame_buttons,
              text = "-",
              width = 9,
              height = 3,
              bg = 'white')

btn16.grid(row = 4, column = 3, padx = 2, pady = 2)

btn17 = Button(frame_buttons,
              text = "1",
              width = 9,
              height = 3,
              bg = 'white')

btn17.grid(row = 5, column = 0, padx = 2, pady = 2)

btn18 = Button(frame_buttons,
              text = "2",
              width = 9,
              height = 3,
              bg = 'white')

btn18.grid(row = 5, column = 1, padx = 2, pady = 2)

btn19 = Button(frame_buttons,
              text = "3",
              width = 9,
              height = 3,
              bg = 'white')

btn19.grid(row = 5, column = 2, padx = 2, pady = 2)

btn20 = Button(frame_buttons,
              text = "+",
              width = 9,
              height = 3,
              bg = 'white')

btn20.grid(row = 5, column = 3, padx = 2, pady = 2)

btn21 = Button(frame_buttons,
              text = "+/-",
              width = 9,
              height = 3,
              bg = 'white')

btn21.grid(row = 6, column = 0, padx = 2, pady = 2)

btn22 = Button(frame_buttons,
              text = "0",
              width = 9,
              height = 3,
              bg = 'white')

btn22.grid(row = 6, column = 1, padx = 2, pady = 2)

btn23 = Button(frame_buttons,
              text = ",",
              width = 9,
              height = 3,
              bg = 'white')

btn23.grid(row = 6, column = 2, padx = 2, pady = 2)

btn24 = Button(frame_buttons,
              text = "=",
              width = 9,
              height = 3,
              bg = 'white')

btn24.grid(row = 6, column = 3, padx = 2, pady = 2)

window.mainloop()
