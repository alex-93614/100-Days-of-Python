#Challenge2 Draw a dashed line

import turtle as t

tim = t.Turtle()

for i in range(50):
    t.forward(10)
    t.penup()
    t.forward(10)
    t.pendown()

t.hideturtle()
screen = t.Screen()
screen.exitonclick()