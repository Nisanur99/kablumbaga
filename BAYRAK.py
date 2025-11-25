import turtle,random
ekran=turtle.Screen()
ekran.bgcolor("red")
kalem=turtle.Turtle()

kalem.pensize(5)
kalem.color("white")


for i in range(5):
     kalem.forward(100)
     kalem.right(144)
kalem.begin_fill()
kalem.circle(100)
kalem.end_fill()
kalem.goto(-200,200)

kalem.color("red")
kalem.begin_fill()
kalem.circle(50)
kalem.end_fill()
kalem.goto(-200,200)
turtle.done()

