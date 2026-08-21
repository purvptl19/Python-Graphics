from turtle import *

speed(0)
bgcolor("black")
color("#FFD700")
width(2)
tracer(5, 0)
hideturtle()

for i in range(12):
    for j in range(20):
        circle(120 - j * 4, 90)
        left(90)
        circle(120 - j * 4, 90)
        left(90)
    left(30)

done()