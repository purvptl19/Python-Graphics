import turtle

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# Medium-slow animation
turtle.tracer(1, 0)

colors = [
    "#FF1493",
    "#FF69B4",
    "#BA55D3",
    "#8A2BE2",
    "#00BFFF",
    "#00FFFF"
]

def flower(size, depth):
    if depth == 0:
        return

    t.color(colors[depth % len(colors)])

    for i in range(6):
        t.circle(size, 60)
        t.left(120)
        t.circle(size, 60)
        t.left(60)

    # Draw smaller flowers around it
    for i in range(6):
        t.forward(size)
        flower(size * 0.35, depth - 1)
        t.backward(size)
        t.left(60)

flower(100, 4)

turtle.done()