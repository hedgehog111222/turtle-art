"""
turtle_patterns.py

Небольшая коллекция геометрических узоров, нарисованных модулем
turtle из стандартной библиотеки Python. Никаких внешних
библиотек устанавливать не нужно — turtle идёт вместе с Python.

Запустите файл и выберите узор номером в открывшемся окне с текстом,
либо измените номер прямо в коде в конце файла.
"""

import turtle
import colorsys


def make_screen():
    """Создаёт и настраивает окно для рисования."""
    screen = turtle.Screen()
    screen.title("Узоры черепашьей графики")
    screen.bgcolor("white")
    screen.setup(width=700, height=700)
    return screen


def make_turtle(speed=0):
    """Создаёт черепашку с разумной скоростью рисования.
    speed=0 — самая быстрая скорость (без анимации шагов)."""
    artist = turtle.Turtle()
    artist.speed(speed)
    artist.hideturtle()
    return artist


def rainbow_color(step, total_steps):
    """Возвращает цвет радуги в зависимости от текущего шага.
    Используется, чтобы узоры были не однотонными, а переливались."""
    hue = step / total_steps
    r, g, b = colorsys.hsv_to_rgb(hue, 0.85, 0.9)
    return (r, g, b)


def draw_spiral_squares(artist, repetitions=90, side_length=200):
    """Узор 1: спираль из уменьшающихся квадратов со сменой цвета."""
    artist.pensize(2)
    for step in range(repetitions):
        artist.pencolor(rainbow_color(step, repetitions))
        artist.forward(side_length)
        artist.left(91)  # угол чуть больше 90 — отсюда и спиральный сдвиг
        side_length -= 1.5


def draw_flower(artist, petals=12, petal_size=150):
    """Узор 2: цветок из перекрывающихся окружностей-лепестков."""
    artist.pensize(2)
    angle_step = 360 / petals
    for step in range(petals):
        artist.pencolor(rainbow_color(step, petals))
        artist.circle(petal_size)
        artist.left(angle_step)


def draw_star_burst(artist, points=36, length=250):
    """Узор 3: звёздный взрыв из прямых линий из одной точки."""
    artist.pensize(1)
    angle_step = 360 / points
    for step in range(points):
        artist.pencolor(rainbow_color(step, points))
        artist.forward(length)
        artist.backward(length)  # возвращаемся в центр перед следующим лучом
        artist.left(angle_step)


def draw_polygon_dance(artist, sides=5, repetitions=36, size=120):
    """Узор 4: многоугольник, поворачивающийся вокруг своего центра."""
    artist.pensize(2)
    angle_step = 360 / repetitions
    interior_turn = 360 / sides
    for step in range(repetitions):
        artist.pencolor(rainbow_color(step, repetitions))
        for _ in range(sides):
            artist.forward(size)
            artist.left(interior_turn)
        artist.left(angle_step)


PATTERNS = {
    "1": ("Спираль квадратов", draw_spiral_squares),
    "2": ("Цветок из окружностей", draw_flower),
    "3": ("Звёздный взрыв", draw_star_burst),
    "4": ("Танец многоугольника", draw_polygon_dance),
}


def choose_pattern():
    """Спрашивает у пользователя в консоли, какой узор рисовать."""
    print("Выберите узор:")
    for key, (name, _) in PATTERNS.items():
        print(f"  {key} — {name}")

    choice = input("Введите номер (1-4), или Enter для случайного: ").strip()

    if choice in PATTERNS:
        return choice

    import random
    return random.choice(list(PATTERNS.keys()))


def main():
    screen = make_screen()
    artist = make_turtle()

    choice = choose_pattern()
    name, draw_function = PATTERNS[choice]

    screen.title(f"Узор: {name}")
    print(f"Рисуем: {name}...")

    artist.penup()
    artist.goto(0, 0)
    artist.pendown()

    draw_function(artist)

    print("Готово! Закройте окно рисунка, чтобы выйти.")
    screen.exitonclick()


if __name__ == "__main__":
    main()
