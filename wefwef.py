from PIL.ImageOps import expand
from customtkinter import *
from PIL import Image

def load_file():
    global file_name
    file_name = filedialog.askopenfilename()
    with open(file_name, 'r', encoding='utf-8')as file:
        text=file.read()
        text_edit.delete(index1:'1.0', index2:'end')
        text_edit лінь писати

file_name = None
window = CTk()
text_edit = CTkTextbox(window)
text_edit.pack(fill='both', expand=True, padt=10)
open_button = CTkButton(window, text='zavantazhyty', command=load_file)
open_button=pack(pady=10)
window.mainloop()