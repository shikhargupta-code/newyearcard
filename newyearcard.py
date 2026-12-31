
import tkinter as tk
import random

root = tk.Tk()
root.title("A Special New Year Surprise ❤️")
root.geometry("900x680")
root.resizable(False, False)

canvas = tk.Canvas(
    root, width=900, height=680,
    bg="#16091f", highlightthickness=0
)
canvas.pack(fill="both", expand=True)

step = 0

message = """My Pyara Sa Baccha ❤️

verrrrrrrrrrrrrrryyyyyyyyyyyyyyyyy happyyyyyyyyyyyyyyyyyyyyyyy newwwwwwwwwwww yearrrrrrrrrrr mera pyara sa betuuuuuuuuuuuu....

Dekhna mera pyara sa bccha ye saal tumhara bhuuuuuuuuuuuuuuuuuut acha rhega mera pyara sa bccha ....... i love you mera betu....

I know mera pyara sa bccha ye saal tumhare liye bhut harsh gya mera pyara bccha, but i promise mera pyara sa bccha mai is saal apna poora de dunga mera pyara sa bccccha aur tumhe bhut happy rkhne ka poora effort krunga mera pyara sa bccha...

I know mera pyara sa bccha maine bhut gltiya ki h aur syd aaj bhi ki h mera pyara sa bccha plsssss mujhe meri glti ko maaf kro mera pyara sa bccha aur mere saath happily new year me enter kro mera betu...

Mai promise krta hu mera pyara sa bccha mai apne ap ko aapke according change kruga aur tumhe hr way me loved feel krauga mera betu...

I loveeeeeeeeeeeeeeeeeeeeeeeeeeeeee youuuuuuuuuuuuuuuuuuuuuuuuu soooooooooooooooooooooooooooooooooooo muchhhhhhhhhhhhhhhhhhhhhh meraaaaaaaaaaaaaaaaaaaaaaaaaaa pyara sa betuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuu i love you so much......

Mai wish kruga mera betu aapka ye year bhuuuuuuuuuuuuuuut acha jaaye aap bhuuuuuuuuuuut happy rho healthy rho aur apne sare goals poore kr paao mera pyara sa bcchaaaaaaaaaaaaaaa.............

I love you tooooooooo muchhhhhhh mera raja beta my eveything...............🥹❤️"""


HEART_COLORS = [
    "#ff1744",
    "#ff4081",
    "#ff69b4",
    "#ff1493",
    "#ffb6c1",
    "#ff3366"
]


# ---------------- HEART ANIMATION HELPER ----------------

def create_floating_hearts(count, min_y=100, max_y=700):
    hearts = []

    for _ in range(count):
        x = random.randint(20, 880)
        y = random.randint(min_y, max_y)

        heart = canvas.create_text(
            x, y,
            text="♥",
            fill=random.choice(HEART_COLORS),
            font=("Arial", random.randint(15, 28), "bold")
        )

        hearts.append({
            "id": heart,
            "speed": random.uniform(1, 2.8),
            "drift": random.choice([-1, 0, 1])
        })

    return hearts


def animate_floating_hearts(hearts, current_step):
    if step != current_step:
        return

    for heart in hearts:
        canvas.move(
            heart["id"],
            heart["drift"],
            -heart["speed"]
        )

        x, y = canvas.coords(heart["id"])

        if y < -30:
            canvas.coords(
                heart["id"],
                random.randint(20, 880),
                700
            )

            canvas.itemconfig(
                heart["id"],
                fill=random.choice(HEART_COLORS)
            )

    root.after(
        35,
        lambda: animate_floating_hearts(
            hearts, current_step
        )
    )


# ---------------- FIRST PAGE ----------------

def show_step_one():
    global step
    step = 1

    canvas.delete("all")
    canvas.configure(bg="#16091f")

    # Background stars
    stars = []

    for _ in range(90):
        x = random.randint(0, 900)
        y = random.randint(0, 680)
        size = random.choice([1, 2, 3])

        star = canvas.create_oval(
            x, y, x + size, y + size,
            fill="#ffffff",
            outline=""
        )

        stars.append(star)

    def twinkle_first():
        if step != 1:
            return

        for star in stars:
            canvas.itemconfig(
                star,
                fill=random.choice([
                    "#ffffff",
                    "#ffd6e7",
                    "#ff9fca",
                    "#ffb6c1"
                ])
            )

        root.after(500, twinkle_first)

    twinkle_first()

    # Floating pink and red hearts
    first_hearts = create_floating_hearts(30)
    animate_floating_hearts(first_hearts, 1)

    # Decorative background glow
    canvas.create_oval(
        180, 80, 720, 600,
        fill="#28132f",
        outline=""
    )

    # Main heading
    canvas.create_text(
        450, 105,
        text="A LITTLE SURPRISE FOR YOU",
        fill="#ffd6e7",
        font=("Georgia", 25, "bold")
    )

    canvas.create_text(
        450, 155,
        text="Made with lots of love ❤️",
        fill="#ff9fc8",
        font=("Georgia", 15, "italic")
    )

    # Envelope
    canvas.create_text(
        450, 285,
        text="💌",
        font=("Arial", 115)
    )

    canvas.create_text(
        450, 405,
        text="My Dearest Avika ❤️",
        fill="#ffffff",
        font=("Georgia", 28, "italic")
    )

    canvas.create_text(
        450, 455,
        text="I have something special for you...",
        fill="#f6c8dc",
        font=("Georgia", 16, "italic")
    )

    # Animated small heart near title
    little_heart = canvas.create_text(
        450, 510,
        text="♥",
        fill="#ff1744",
        font=("Arial", 25, "bold")
    )

    heart_sizes = [20, 25, 30, 25]
    heart_index = [0]

    def pulse_first_heart():
        if step != 1:
            return

        canvas.itemconfig(
            little_heart,
            font=(
                "Arial",
                heart_sizes[heart_index[0]],
                "bold"
            )
        )

        heart_index[0] = (
            heart_index[0] + 1
        ) % len(heart_sizes)

        root.after(250, pulse_first_heart)

    pulse_first_heart()

    # Open letter button
    button = tk.Button(
        root,
        text="OPEN MY LETTER 💌",
        font=("Arial", 15, "bold"),
        bg="#ff4081",
        fg="white",
        activebackground="#ff80ab",
        activeforeground="white",
        relief="flat",
        padx=25,
        pady=12,
        cursor="hand2",
        command=start_newyear_animation
    )

    canvas.create_window(
        450, 585,
        window=button
    )


# ---------------- NEW YEAR ANIMATION ----------------

def start_newyear_animation():
    global step
    step = 10

    canvas.delete("all")
    canvas.configure(bg="#080d24")

    # Stars
    stars = []

    for _ in range(120):
        x = random.randint(0, 900)
        y = random.randint(0, 450)
        size = random.choice([1, 2, 3])

        star = canvas.create_oval(
            x, y, x + size, y + size,
            fill="white",
            outline=""
        )

        stars.append(star)

    # Moon glow
    canvas.create_oval(
        665, 30, 845, 210,
        fill="#26365a",
        outline=""
    )

    canvas.create_oval(
        690, 55, 820, 185,
        fill="#fff1c2",
        outline="#fff6d8",
        width=2
    )

    canvas.create_text(
        755, 115,
        text="🌙",
        font=("Arial", 65)
    )

    canvas.create_rectangle(
        0, 610, 900, 680,
        fill="#10172e",
        outline=""
    )

    # Sky lanterns
    lanterns = []

    for _ in range(12):
        x = random.randint(30, 850)
        y = random.randint(350, 700)

        glow = canvas.create_oval(
            x - 18, y - 18,
            x + 18, y + 18,
            fill="#563b31",
            outline=""
        )

        body = canvas.create_polygon(
            x - 12, y - 10,
            x + 12, y - 10,
            x + 10, y + 17,
            x - 10, y + 17,
            fill="#ff9e54",
            outline="#ffcf8b",
            width=2
        )

        flame = canvas.create_oval(
            x - 4, y + 5,
            x + 4, y + 13,
            fill="#fff2a1",
            outline=""
        )

        base = canvas.create_line(
            x - 7, y + 17,
            x + 7, y + 17,
            fill="#ffd69a",
            width=2
        )

        lanterns.append({
            "glow": glow,
            "body": body,
            "flame": flame,
            "base": base,
            "speed": random.uniform(1, 2.5),
            "drift": random.choice([-0.5, 0.5])
        })

    def animate_lanterns():
        if step != 10:
            return

        for lantern in lanterns:
            for item in [
                lantern["glow"],
                lantern["body"],
                lantern["flame"],
                lantern["base"]
            ]:
                canvas.move(
                    item,
                    lantern["drift"],
                    -lantern["speed"]
                )

            coords = canvas.coords(lantern["body"])

            if coords and coords[1] < -40:
                x = random.randint(30, 850)
                y = 680

                canvas.coords(
                    lantern["glow"],
                    x - 18, y - 18,
                    x + 18, y + 18
                )

                canvas.coords(
                    lantern["body"],
                    x - 12, y - 10,
                    x + 12, y - 10,
                    x + 10, y + 17,
                    x - 10, y + 17
                )

                canvas.coords(
                    lantern["flame"],
                    x - 4, y + 5,
                    x + 4, y + 13
                )

                canvas.coords(
                    lantern["base"],
                    x - 7, y + 17,
                    x + 7, y + 17
                )

        root.after(40, animate_lanterns)

    animate_lanterns()

    def animate_stars():
        if step != 10:
            return

        for star in stars:
            canvas.itemconfig(
                star,
                fill=random.choice([
                    "white",
                    "#ffe6a6",
                    "#a6c8ff",
                    "#ffffff"
                ])
            )

        root.after(400, animate_stars)

    animate_stars()

    # Greeting panel
    canvas.create_rectangle(
        75, 230, 825, 455,
        fill="#151c3d",
        outline="#e9b6ce",
        width=2
    )

    heading = canvas.create_text(
        450, 280,
        text="",
        fill="#ffe6a6",
        font=("Georgia", 32, "bold")
    )

    main_text = canvas.create_text(
        450, 350,
        text="",
        fill="#ffb6d9",
        font=("Georgia", 18, "bold")
    )

    subtitle = canvas.create_text(
        450, 410,
        text="",
        fill="white",
        font=("Georgia", 15, "italic")
    )

    heading_text = "HAPPY NEW YEAR"

    def type_heading(index=0):
        if step != 10:
            return

        if index <= len(heading_text):
            canvas.itemconfig(
                heading,
                text=heading_text[:index]
            )

            root.after(
                120,
                lambda: type_heading(index + 1)
            )

        else:
            animate_main_text(18)

    def animate_main_text(size):
        if step != 10:
            return

        canvas.itemconfig(
            main_text,
            text="MERA PYARA SA BACCHA ❤️",
            font=("Georgia", size, "bold")
        )

        if size < 34:
            root.after(
                70,
                lambda: animate_main_text(size + 1)
            )
        else:
            type_subtitle()

    subtitle_text = (
        "May your year be filled with love and happiness ✨"
    )

    def type_subtitle(index=0):
        if step != 10:
            return

        if index <= len(subtitle_text):
            canvas.itemconfig(
                subtitle,
                text=subtitle_text[:index]
            )

            root.after(
                55,
                lambda: type_subtitle(index + 1)
            )

    type_heading()

    root.after(10000, show_step_two)


# ---------------- LETTER PAGE ----------------

def show_step_two():
    global step
    step = 2

    canvas.delete("all")
    canvas.configure(bg="#160f27")

    canvas.create_rectangle(
        65, 35, 835, 640,
        fill="#211633",
        outline="#e6a9c6",
        width=3
    )

    canvas.create_text(
        450, 80,
        text="A LETTER FROM MY HEART ❤️",
        fill="#ffd6e7",
        font=("Georgia", 24, "bold")
    )

    canvas.create_text(
        450, 130,
        text="Dear Avika ❤️",
        fill="#ffb6d9",
        font=("Georgia", 21, "italic")
    )

    text_box = tk.Text(
        root,
        width=67,
        height=20,
        font=("Georgia", 12),
        bg="#fff0f5",
        fg="#42243a",
        wrap="word",
        relief="flat",
        padx=15,
        pady=15,
        spacing1=5,
        spacing3=5
    )

    scrollbar = tk.Scrollbar(
        root,
        command=text_box.yview
    )

    text_box.configure(
        yscrollcommand=scrollbar.set
    )

    canvas.create_window(
        435, 380,
        window=text_box,
        width=620,
        height=390
    )

    canvas.create_window(
        755, 380,
        window=scrollbar,
        height=390
    )

    def type_message(index=0):
        if step != 2:
            return

        if index < len(message):
            text_box.insert("end", message[index])
            text_box.see("end")

            root.after(
                12,
                lambda: type_message(index + 1)
            )

        else:
            text_box.config(state="disabled")

    type_message()

    next_button = tk.Button(
        root,
        text="NEXT SURPRISE 💕",
        font=("Arial", 13, "bold"),
        bg="#ff4081",
        fg="white",
        activebackground="#ff80ab",
        relief="flat",
        padx=20,
        pady=10,
        cursor="hand2",
        command=show_step_three
    )

    canvas.create_window(
        450, 625,
        window=next_button
    )


# ---------------- FINAL ANIMATED PAGE ----------------

def show_step_three():
    global step
    step = 3

    canvas.delete("all")
    canvas.configure(bg="#16091f")

    # Stars
    stars = []

    for _ in range(100):
        x = random.randint(0, 900)
        y = random.randint(0, 680)
        size = random.choice([1, 2, 3])

        star = canvas.create_oval(
            x, y, x + size, y + size,
            fill="#ffffff",
            outline=""
        )

        stars.append(star)

    def twinkle():
        if step != 3:
            return

        for star in stars:
            canvas.itemconfig(
                star,
                fill=random.choice([
                    "#ffffff",
                    "#ffd6e7",
                    "#ff9fca",
                    "#ffb6c1"
                ])
            )

        root.after(450, twinkle)

    twinkle()

    # Floating hearts
    final_hearts = create_floating_hearts(35)
    animate_floating_hearts(final_hearts, 3)

    # Heading
    heading = canvas.create_text(
        450, 110,
        text="",
        fill="#ffb6d9",
        font=("Georgia", 27, "bold")
    )

    heading_text = "HAPPY NEW YEAR 2027 ❤️"

    def type_heading(index=0):
        if step != 3:
            return

        if index <= len(heading_text):
            canvas.itemconfig(
                heading,
                text=heading_text[:index]
            )

            root.after(
                100,
                lambda: type_heading(index + 1)
            )

    type_heading()

    # Subtitle
    subtitle = canvas.create_text(
        450, 200,
        text="",
        fill="#ffffff",
        font=("Georgia", 17, "italic"),
        width=700,
        justify="center"
    )

    subtitle_text = (
        "A new year, a new beginning, "
        "and a lifetime of love with you..."
    )

    def type_subtitle(index=0):
        if step != 3:
            return

        if index <= len(subtitle_text):
            canvas.itemconfig(
                subtitle,
                text=subtitle_text[:index]
            )

            root.after(
                55,
                lambda: type_subtitle(index + 1)
            )

    root.after(2500, type_subtitle)

    # Big glowing pink/red heart
    heart_shadow = canvas.create_text(
        450, 355,
        text="♥",
        fill="#ff69b4",
        font=("Arial", 100, "bold")
    )

    heart_glow = canvas.create_text(
        450, 355,
        text="♥",
        fill="#ff1744",
        font=("Arial", 65, "bold")
    )

    # Avika name
    canvas.create_text(
        450, 450,
        text="AVIKA ❤️",
        fill="#ffb6d9",
        font=("Georgia", 38, "bold")
    )

    # Pulsing heart
    sizes = [60, 70, 80, 90, 80, 70]
    pulse_index = [0]

    def pulse_heart():
        if step != 3:
            return

        size = sizes[pulse_index[0]]

        canvas.itemconfig(
            heart_glow,
            font=("Arial", size, "bold"),
            fill=random.choice([
                "#ff1744",
                "#ff4081",
                "#ff1493"
            ])
        )

        canvas.itemconfig(
            heart_shadow,
            font=("Arial", size + 20, "bold")
        )

        pulse_index[0] = (
            pulse_index[0] + 1
        ) % len(sizes)

        root.after(220, pulse_heart)

    pulse_heart()

    canvas.create_line(
        270, 510, 630, 510,
        fill="#ff69b4",
        width=2
    )

    canvas.create_text(
        450, 555,
        text="Forever yours... 💗",
        fill="#ffe6f0",
        font=("Georgia", 22, "italic")
    )

    canvas.create_text(
        450, 620,
        text="I LOVE YOU SO MUCH ❤️",
        fill="#ff4081",
        font=("Georgia", 18, "bold")
    )


# ---------------- START APPLICATION ----------------

show_step_one()

root.mainloop()
