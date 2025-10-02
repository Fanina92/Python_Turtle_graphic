import turtle
from turtle import Turtle, Screen
import tkinter as tk
import random
root = tk.Tk()
root.lift()
root.attributes('-topmost', True)
root.after_idle(root.attributes, '-topmost', False)  # so it behaves normally later
root.mainloop()
turtle.colormode(255)

Tim = Turtle()
screen = Screen()
Tim.shape("turtle")

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)


angles = [0, 90, 180, 270, 360]
Tim.speed(60)
Tim.width(2)

r = 100
Tim.color(random_color())

for i in range(60):  # 1, 6, 11, 16, 21, ..., 351, 356
    Tim.color(random_color())

    Tim.right(6)
    Tim.circle(r)

screen.exitonclick()







