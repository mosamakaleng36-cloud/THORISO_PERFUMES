import turtle

screen = turtle.Screen()
screen.bgcolor("white")
screen.setup(width=800, height=800)
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.penup()
t.color("cyan")

lines = [
    {"text": "HELLO", "target_x": -300, "target_y": 340,
        "max_font": 35, "color": "cyan"},
    {"text": "WELCOME", "target_x": -260,
        "target_y": 300, "max_font": 35, "color": "lime"},
    {"text": "TO MY BANK APP", "target_x": -180, "target_y": 250,
        "max_font": 35, "color": "lime"}
]

step = 0
font_size = 5
x, y = 0, 0


def animate():
    global step, font_size, x, y

    if step >= len(lines):
        screen.update
        return

    line = lines[step]

    t.clear()

    for i in range(step):
        t.goto(lines[i]["target_x"], lines[i]["target_y"])
        t.color(lines[i]["color"])
        t.write(lines[i]["text"], align="center", font=(
            "Arial", lines[i]["max_font"], "bold"))

    dx = (line["target_x"] - x)*0.1
    dy = (line["target_y"] - y)*0.1
    x += dx
    y += dy

    if font_size < line["max_font"]:
        font_size += 2

    t.goto(x, y)
    t.color(line["color"])
    t.write(line["text"], align="center", font=(
        "Arial", int(font_size), "bold"))

    screen.update()

    reached_pos = abs(x - line["target_x"]
                      ) < 2 and abs(y - line["target_y"]) < 2
    reached_font = font_size >= line["max_font"]

    if reached_pos and reached_font:
        step += 1
        font_size = 5
        x, y = 0, 0

    screen.ontimer(animate, 150)


animate()

font_big = ("Arial", 35, "bold")
font_menu = ("Arial", 15, "normal")
balance = 1000


def show_menu(t, font):
    t.goto(-300, 200)
    t.color("black")
    t.write("1: Check Balance", align="center", font=font)

    t.goto(-300, 180)
    t.write("2: Deposit Money", align="center", font=font)

    t.goto(-292, 160)
    t.write("3: Withdraw Money", align="center", font=font)

    t.goto(-346, 140)
    t.write("4: EXIT", align="center", font=font)


def check_balance():
    show_menu(t, font_menu)
    t.goto(0, -100)
    t.color("lime")
    t.write(f"Your balance: R{balance}", align="center", font=font_menu)


def deposit():
    show_menu(t, font_menu)
    t.goto(0, -100)
    t.color("lime")
    t.write(
        f"Deposit fearture coming soon!: R{balance}", align="center", font=font_menu)


def withdraw():
    show_menu(t, font_menu)
    t.goto(0, -100)
    t.color("lime")
    t.write(
        f"withdraw fearture coming soon!: R{balance}", align="center", font=font_menu)


while True:
    # print("2. Deposit Money")
    # print("3. Withdraw Money")
    # print("4. Exit")

    choice = screen.textinput(
        "MY BANK APP", "1.Check balance 2. Deposit 3.Withdrawal 4.Exit")

    if choice == None:
        break

    if choice == "1":
        check_balance()
    elif choice == "2":
        amount = screen.numinput("Deposit", "Enter amount:")
        if amount:
            deposit(amount)
    elif choice == "3":
        amount = screen.numinput("withdraw", "Enter amount:")
        if amount:
            withdraw(amount)
    elif choice == "4":
        t.goto(-210, 100)
        t.color("lime")
        t.write("THANKS FOR USING MY BANK App!",
                align="center", font=font_menu)
        screen.update()
        turtle.ontimer(turtle.bye, 2500)
        break
    else:
        print("Invalid choice, try again")


turtle.done()
