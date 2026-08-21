import turtle
import math
import random
import colorsys

def heart_point(t, scale=15):
    """Parametric heart curve point at parameter t (0 to 2*pi)."""
    x = 16 * (math.sin(t) ** 3)
    y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
    return x * scale, y * scale

def main():
    screen = turtle.Screen()
    screen.setup(width=800, height=800)
    screen.bgcolor("#000000")
    screen.title("Nebula Heart")
    screen.tracer(0)  # manual updates for smooth animation

    swarm_size = 300
    particles = []
    targets = []

    for i in range(swarm_size):
        p = turtle.Turtle(shape="circle")
        p.speed(0)
        p.penup()
        p.shapesize(0.2)

        # Start scattered randomly (nebula cloud look)
        angle = random.uniform(0, 2 * math.pi)
        dist = random.uniform(50, 300)
        p.goto(dist * math.cos(angle), dist * math.sin(angle))

        # Nebula-style color: hue based on position/index
        hue = random.uniform(0.55, 0.85)  # blue-purple-pink range
        r, g, b = colorsys.hsv_to_rgb(hue, 0.8, 1.0)
        p.color(r, g, b)

        particles.append(p)

        # Target point on the heart curve for this particle
        t = (i / swarm_size) * 2 * math.pi
        tx, ty = heart_point(t)
        # jitter a little so it doesn't look like a perfect outline
        tx += random.uniform(-6, 6)
        ty += random.uniform(-6, 6)
        targets.append((tx, ty))

    steps = 150
    for step in range(steps):
        for p, (tx, ty) in zip(particles, targets):
            cx, cy = p.pos()
            nx = cx + (tx - cx) * 0.05
            ny = cy + (ty - cy) * 0.05
            p.goto(nx, ny)
        screen.update()

    # Gentle pulsing glow once the heart has formed
    pulse_frames = 200
    for frame in range(pulse_frames):
        glow = 0.5 + 0.5 * math.sin(frame * 0.1)
        for i, p in enumerate(particles):
            hue = (0.55 + 0.3 * (i / swarm_size) + frame * 0.001) % 1.0
            r, g, b = colorsys.hsv_to_rgb(hue, 0.7, 0.6 + 0.4 * glow)
            p.color(r, g, b)
        screen.update()

    screen.mainloop()

if __name__ == "__main__":
    main()