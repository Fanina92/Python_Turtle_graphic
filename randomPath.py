from turtle import Turtle, Screen
import tkinter as tk
root = tk.Tk()
root.lift()
root.attributes('-topmost', True)
root.after_idle(root.attributes, '-topmost', False)  # so it behaves normally later
root.mainloop()

Tim = Turtle()
screen = Screen()
Tim.shape("turtle")
Tim.width(3)

color_names = ["DarkOrchid1", "red1", "RoyalBlue1", "yellow", "sienna1", "turquoise1","wheat3","SpringGreen"]
def poly_draw(side_num):
    for i in range(side_num):
        Tim.forward(100)
        Tim.right(360/side_num)

for i in range(3, 11):
    Tim.color(color_names[i % len(color_names)])
    poly_draw(i)




screen.exitonclick()




