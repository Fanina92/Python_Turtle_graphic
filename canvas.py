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

color_names = ["DarkOrchid1", "red1", "RoyalBlue1", "yellow", "sienna1", "turquoise1","wheat3","SpringGreen"]

Tim.speed(60)
Tim.width(2)
r = 100

for i in range(60):
    Tim.color(color_names[i % len(color_names)])

    Tim.right(6)
    Tim.circle(r)

screen.exitonclick()

