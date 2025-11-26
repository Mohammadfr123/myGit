import turtle
import math
import time

# Setup screen
screen = turtle.Screen()
screen.bgcolor("black")

# Create turtle
pen = turtle.Turtle()
pen.color("red")
pen.pensize(3)
pen.speed(0)
pen.hideturtle()

# Function to draw heart with a scaling factor
def draw_heart(scale):
    pen.penup()
    pen.goto(0, 0)
    pen.pendown()
    pen.begin_fill()
    for i in range(360):
        angle = math.radians(i)
        x = 16 * math.sin(angle)**3
        y = 13 * math.cos(angle) - 5 * math.cos(2*angle) - 2 * math.cos(3*angle) - math.cos(4*angle)
        x *= scale
        y *= scale
        if i == 0:
            pen.penup()
            pen.goto(x, y)
            pen.pendown()
        else:
            pen.goto(x, y)
    pen.end_fill()

# Animation loop (pulsing heart)
scale = 10
direction = 1

while True:
    pen.clear()
    draw_heart(scale)
    # Adjust scale for pulse effect
    scale += 0.3 * direction
    if scale > 12 or scale < 8:
        direction *= -1
    time.sleep(0.0005)

# Keep window open
turtle.done()