from turtle import *
import colorsys

speed(0)
setposition(-40, 35)
bgcolor("black")
hideturtle()

h = 0
for i in range(160):
    for c in range(5):
        color(colorsys.hsv_to_rgb(h, 1, 1))
        h += 0.005
        if h > 1:
            h = 0
        fd(40)
        circle(160 - i, 100)
        left(90)
        circle(160 - i, 100)
        right(61)

done()