1   import turtle
2   import math
3
4   def draw_digital_bmw():
5       screen = turtle.Screen()
6       screen.setup(width=800, height=800)
7       screen.bgcolor("#050505")
8       screen.title("BMW")
9       screen.tracer(1)
10      t = turtle.Turtle()
11      t.hideturtle()
12      t.speed(0)
13
14      COLORS = {
15          "blue": "#0066AD",
16          "white": "#FFFFFF",
17          "chrome": "#E0E0E0",
18          "grid": "#222222"