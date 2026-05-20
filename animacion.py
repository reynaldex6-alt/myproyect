import turtle
import colorsys

window = turtle.Screen()
window.bgcolor("black")
window.title("Animación Geométrica en mi Dell")

t = turtle.Turtle()
t.speed(0)
t.width(2)

lineas = 300

for i in range(lineas):
    color = colorsys.hsv_to_rgb(i / lineas, 1.0, 1.0)
    t.pencolor(color)
    t.forward(i * 2)
    t.right(59)

turtle.done()