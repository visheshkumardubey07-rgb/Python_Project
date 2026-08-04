import turtle
import math
import colorsys

# Screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("♡ Heart Loop ♡")

# Turtle
t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.penup()

scale = 18
hue = 0

while True:
    t.clear()

    for i in range(250):
        angle = i * (2 * math.pi) / 250

        x = 16 * (math.sin(angle) ** 3) * scale
        y = (
            13 * math.cos(angle)
            - 5 * math.cos(2 * angle)
            - 2 * math.cos(3 * angle)
            - math.cos(4 * angle)
        ) * scale

        r, g, b = colorsys.hsv_to_rgb(hue, 1, 1)
        t.color(r, g, b)

        t.goto(x, y)
        t.write("♡", align="center", font=("Arial", 12, "bold"))

        hue += 0.0008
        if hue > 1:
            hue = 0

    screen.update()