from customtkinter import*

win = CTk()
for i in range(64):
    if (i//8)%2 !=0:
        if (i%8)%2 !=0:
            color = 'black'
        else:
            color = 'white'
    else:
        if (i%8)%2 != 0:
            color = 'white'
        else:
            color = 'black'
    CTkButton(
        win,
        fg_color=color,
        text = f'',
        width=60, height=60
    ).grid(row=i//8, column=i%8, padx=5, pady=5)
win.mainloop()