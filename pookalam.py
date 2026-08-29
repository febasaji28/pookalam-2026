import turtle 
screen = turtle.Screen()
screen.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
t.hideturtle()

t.penup()
t.goto(0,70)
t.pendown()
t.setheading(0)
t.color("dark green")
t.fillcolor("green")
t.begin_fill()
for _ in range(36):
    for _ in range(4):
        t.forward(100)
        t.right(90)
    t.right(10)
t.end_fill()



t.penup()
t.goto(0,-20)
t.pendown()
t.setheading(0)
t.color("white")
t.fillcolor("red")
t.begin_fill()
t.circle(90)
t.end_fill()


t.penup()
t.goto(0,0)
t.setheading(0)
t.pendown()
t.color("white")
t.fillcolor("#DD614A")
t.begin_fill()
t.circle(70)
t.end_fill()

t.penup()
t.goto(0,20)
t.pendown()
t.color("white")
t.fillcolor("#FFE66D")
t.begin_fill()
t.circle(50)
t.end_fill()

t.penup()
t.goto(0,70)
t.pendown()
t.setheading(0)
t.color("white")
for _ in range(36):
    for _ in range(4):
        t.forward(40)
        t.right(90)
    t.right(10)
t.end_fill()

const link = document.createElement("a");
link.download = "my-pookalam-2026.png";
link.href = canvas.toDataURL("image/png");
link.click();
turtle.done()