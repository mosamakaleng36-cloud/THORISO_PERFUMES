screen = turtle.Screen()
screen.bgcolor("white")
screen.setup(width=800, height=800)
screen.title("My BANK App")

t = turtle.Turtle()
t.hideturtle()
t.penup()


font_big = ("Arial", 35, "bold")
font_menu = ("Arial", 15, "normal")

t.goto(-300, 340)
t.color("cyan")
t.write("HELLO ", align="center", font=font_big)

t.goto(-260, 300)
t.color("lime")
t.write("WELCOME ", align="center", font=font_big)

t.goto(-180, 250)
t.color("lime")
t.write("TO MY BANK APP ", align="center", font=font_big)

screen.update()
turtle.ontimer(lambda: show_menu(t, font_menu), 2000)
