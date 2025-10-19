import customtkinter as ctk
from ossapi import Ossapi

api = Ossapi('44335', 'UxdNTNICGDWlbtnfvEGE4jnqv9xmsxsu0q4KtMBR')

wind = ctk.CTk()
wind.title('click at circles')
wind.geometry('1000x1000')

label = ctk.CTkLabel(wind, text="", font=('Arial', 16))
label.pack(pady=10)

def infoosu():
    scores = api.user_scores(user_id=36017327, type='recent', mode='osu', limit=1)

    if not scores:
        label.configure(text="Немає недавніх ігор")
        return

    score = scores[0]   # перший (останній) результат
    acc = score.accuracy * 100  # воно дає значення 0.97 → множимо на 100
    pipi = score.pp
    label.configure(text=f"Accuracy: {acc:.2f}%"
                         f"pp: {pipi:.2f}")

def user_info():
    ab_user = api.user(44335)

    scoreus = ab_user.friends
    label.configure(text=f"{scoreus}")
open_button = ctk.CTkButton(wind, text='zavantazhyty', command=infoosu)
open_button.pack(padx=20, pady=20)
druga_button = ctk.CTkButton(wind, text='about user', command=user_info)
druga_button.pack(padx=20, pady=60)

wind.mainloop()