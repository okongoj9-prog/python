
from turtle import *

speed(0)
bgcolor("#123a44")
hideturtle()

def petal(radius, heading, fill):
    penup()
    goto(0, 10)
    seth(heading - 30)
    pendown()
    color("#5a2a0c", fill)
    begin_fill()
    circle(radius, 60)
    end_fill()

def blob(x, y, r, pen, fill):
    penup()
    goto(x, y - r)
    seth(0)
    pendown()
    color(pen, fill)
    begin_fill()
    circle(r)
    end_fill()

pensize(3)
for i in range(20):
    petal(265, i * 18, "3b4501a")
for i in range(20):
    petal(220, i * 18 + 9, "#d9740980")

for side in (-1, 1):
    blob(side * 92, 88, 40, "#5a2989")
    blob(side * 92, 92, 22, "#b86988")

blob(0, -5, 120, "#5a2a0c", "#f0b689")
blob()