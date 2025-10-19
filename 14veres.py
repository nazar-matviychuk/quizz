from customtkinter import *
from PIL import Image

window = CTk()
window.title('click at circles')
img_ctk = CTkImage(Image.open("osu.png"), size=(1722,1080 ))

label = CTkLabel(window, text='', image=img_ctk)
label.pack(pady=20)

window.mainloop()
