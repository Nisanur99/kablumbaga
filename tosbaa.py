import turtle,random
ekran=turtle.Screen()
ekran.bgcolor("pink")
def cokgen(kalinlik,renk,kenar):

    kalem=turtle.Turtle()
    kalem.pensize(kalinlik)
    kalem.color("black")
    for i in range(kenar):
        for i in range(kenar):
            kalem.speed(10)
            kalem.forward(50)
            kalem.right(360/kenar)
        kalem.right(360/kenar)
    turtle.done()
#ANA PROGRAM
cokgen(6,"black",20)



























































