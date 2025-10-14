#turtle ekrana çizimler yapmamızı sağlayan kütüphanedir.

import turtle

pencere = turtle.Screen()
pencere.bgcolor("black")
pencere.title("Turtle ile Çizim")

kalem=turtle.Turtle()
kalem.pensize(3)
kalem.color("blue")

for _ in range(4):
    kalem.forward(100)  # 100 birim ileri git
    kalem.right(90)     # 90 derece sağa dön
turtle.done()