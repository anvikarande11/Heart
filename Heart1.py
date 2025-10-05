
import turtle
import math

t = turtle.Turtle()
t.color("red")
t.speed(0)
turtle.bgcolor("pink")

def core(n):
    x = 16 * math.sin(n)**3
    y = 13 * math.cos(n) - 5 * math.cos(2*n) - 2 * math.cos(3*n) - math.cos(4*n)
    return x, y

t.penup()

# smooth drawing speed
for i in range(1, 15):
    t.penup()
    t.goto(0, 0)
    t.pendown()
    for n in range(0, 628, 12):  # controls drawing speed
        x, y = core(n / 100)
        t.goto(x * i, y * i)

t.hideturtle()
turtle.done()

