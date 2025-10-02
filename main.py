from tkinter import *
from tkinter import ttk
from tkinter.messagebox import askyesno
import re
from random import choice
from string import ascii_uppercase

def get_random_word():
    with open('dict.txt', 'r') as f:
        return choice(f.readlines()).strip()

def restart(title):
    global current_spray, random_word
    if askyesno(title=title, message='Start over?', detail=f'word was {random_word}'):
        current_spray = 0
        random_word = get_random_word()
        user_word.set('_' * len(random_word))
        label_var.set(f'Welcome to {GAME_NAME}, butcher!')
        gallow.config(image=sprays[current_spray])
        for button in buttons:
            button['state'] = NORMAL
    else:
        game.destroy()

def click_button(letter):
    global current_spray
    [item for item in buttons if item['text'] == letter].pop()['state'] = DISABLED
    user_word.set(''.join(list(map(
        lambda x: x if x == letter or x in user_word.get() else '_',
        random_word
        ))))
    if letter not in random_word:
        if current_spray < len(sprays) - 1:
            current_spray += 1
            gallow.config(image=sprays[current_spray])
        if current_spray > len(sprays) - 2:
            label_var.set("You lost")
            restart("You lost")
    elif user_word.get() == random_word:
        label_var.set("You won!")
        restart("You won!")
        

    
GAME_NAME = 'Gallows'
LETTERS = ascii_uppercase


random_word = get_random_word()
    
#with open('spray.txt', 'r') as f: # garbage code
#    lines = f.readlines()
#    sprays = []
#    for i in range(0, len(lines), 7):
#        spray = ''
#        for k in range(i, i+7):
#            spray += lines[k]
#        sprays.append(spray)


game = Tk()
game.title(GAME_NAME)
game.geometry('500x500')

sprays = [PhotoImage(file=f'./sprays/{i}.png') for i in range(1, 7)]

user_word = StringVar(value='_' * len(random_word))
label_var = StringVar(value=f'Welcome to {GAME_NAME}, butcher!')

columns = 9
current_spray = 0

label = Label(textvariable=label_var)
word = Label(textvariable=user_word, font=('Arial', 14))
gallow = Label(image=sprays[current_spray])

label.grid(row=4, columnspan=columns)
word.grid(row=3, columnspan=columns)
gallow.grid(row=5, columnspan=columns)

buttons = [Button(text=letter, command=lambda l=letter: click_button(l)) for letter in LETTERS]
for i in range(len(buttons)):
    buttons[i].grid(row=i // columns, column=i % columns)
    game.columnconfigure(index=i % columns, weight=1)

game.mainloop()
