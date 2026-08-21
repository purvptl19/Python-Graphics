import turtle
import math
import random

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("black")

# Create the turtle
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.pensize(1)

# Define colors
colors = ["red", "blue", "lime", "yellow", "cyan", "magenta", "orange", "pink"]

# Draw the heart curve with stars
for i in range(120):
    t.penup()
    t.goto(0, 0)

    # Calculate angle
    angle = i * (math.pi * 2) / 120

    # Parametric equations for heart shape
    x = 16 * (math.sin(angle) ** 3) * 12
    y = (13 * math.cos(angle)
         - 5 * math.cos(2 * angle)
         - 2 * math.cos(3 * angle)
         - math.cos(4 * angle)) * 12

    # Choose random color
    c = random.choice(colors)
    t.color(c)

    # Draw star at the point
    t.pendown()
    t.goto(x, y)
    for _ in range(8):
        t.forward(6)
        t.backward(6)
        t.right(45)

# Finish drawing
turtle.done()