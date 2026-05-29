# for making square
import turtle

#turtle set
pen = turtle.Turtle()
pen.speed(2)
pen.color("black")
pen.fillcolor("red")

pen.begin_fill()

for i in range(4):
    pen.forward(100)
    pen.right(90)

pen.end_fill()

turtle.done()