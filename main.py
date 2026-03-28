import tkinter as tk
import random

window = tk.Tk()
window.title("Random Password Generator")
window.geometry("400x400")

def Generator():
    one = random.randint(1, 10000000000000000000000000)
    two = random.choice("`!@#$%^&*()_+=-|\][:';<,>.?/]")
    three = random.random()

    global password

    password = (str(one) + str(two) + (three))
    
title = tk.Label(window, text = "Random Password Generator", color = "red", bg = "green")
title.pack()

button = tk.Button(window, text = "Generate", relief = "ridge", command = Generator)
button.pack()

answer = tk.Label(window, text = password)
answer.pack()

window.mainloop()