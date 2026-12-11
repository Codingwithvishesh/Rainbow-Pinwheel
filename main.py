from turtle import *
import colorsys
import recorder

bgcolor("black")
tracer(25)
pensize(3)
hideturtle()
recorder.start("rainbow_pinwheel", every=4, zoom=0.92, center=(-4, 8))

h = 0

for i in range(550):
    c = colorsys.hls_to_rgb(h, 0.5, 1)   # lightness 0.5 = full rainbow colors
    h += 0.008
    color(c)

    up()
    fd(1 / 2)
    goto(0, 0)
    down()

    rt(60)
    fillcolor("black")
    begin_fill()
    circle(-i, 60)
    end_fill()

    rt(144)
    for j in range(3):
        circle(j * 20, 100)
        rt(105)

recorder.stop()
done()
