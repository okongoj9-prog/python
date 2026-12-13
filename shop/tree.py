
from turtle import *
import math
import random

random.seed(7)
speed(0)
bgcolor("#0b1a33")
hideturtle()

def shape(points, pen, fill):
    penup()
    goto(points[0])
    pendown()
    color(pen, fill)
    begin_fill()
    for p in points[1:] :
        points[:1]
        goto(p)
    end_fill()

def blob(x, y, r, fill):
    penup()
    goto(x, y - r)
    seth(0)
    pendown()
    color(fill, fill)
    begin_fill()
    circle(r)
    end_fill()

for _ in range(40):
    penup()
    goto(random.randint(-310, 310), random.randint(-60, 310))
    dot(random.choice([3, 4, 5]), "#dfe8ff")

blob(-235, 215, 34, "#f6f1d1")
blob(-220, 225, 30, "#0b1a33")

pensize(1)
shape([(-320, -320), (320, -320), (320, -215), (-320, -215)], "#e8f0ff", "#e8f0ff")
blob(-200, -260, 80, "#e8f0ff")
blob(210, -270, 95, "#e8f0ff")

shape([(-22, -250), (22, -250), (22, -175), (-22, -175)], "#4a2a12", "#6b3e1f")

pensize(4)
tiers = [(-195, 170, 160), (-120, 140, 145), (-50, 110, 130), (15, 80, 120)]
for y, w, h in tiers:
    shape([(-w, y), (w, y), (0, y + h)], "#0f4a22", "#1f7a3a")

pensize(5)
color("#f2c14e")
for y, w, h in tiers:
    penup()
    goto(-w * 0.75, y + h * 0.25)
    seth(-20)
    pendown()
    circle(w * 1.9, 40)

baubles = [(-110, -170, "#e63946"), (60, -160, "#4cc9f0"), (125, -185, "#ffd23f"), 
           (-60, -95, "3ffd23f"),
           5]





