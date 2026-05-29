import turtle

pen = turtle.Turtle()
turtle.bgcolor("black")
colors = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]
pen.pensize(3)
pen.speed(10)

while True:
    for i in range(100):
        pen.color(colors[i % len(colors)])  # cycle through rainbow colors
        pen.forward(i * 2)
        pen.right(45)

turtle.done()
