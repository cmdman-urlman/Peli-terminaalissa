import os
import random
import sys

# Alustakohtainen näppäimen lukeminen
if os.name == "nt":  # Windows
    import msvcrt

    def get_key():
        while True:
            key = msvcrt.getch()
            if key == b'\xe0' or key == b'\x00':  # Nuolinäppäimet
                key = msvcrt.getch()
                return key
else:  # Linux/macOS
    import tty
    import termios

    def get_key():
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            key = sys.stdin.read(1)
            if key == '\x1b':  # ESC-sekvenssi nuolinäppäimille
                key += sys.stdin.read(2)
            return key
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

# Labyrintin koko
WIDTH, HEIGHT = 15, 10

def luo_labyrintti():
    lab = []
    for y in range(HEIGHT):
        rivi = ""
        for x in range(WIDTH):
            if x == 0 or y == 0 or x == WIDTH-1 or y == HEIGHT-1:
                rivi += "#"
            else:
                rivi += "#" if random.random() < 0.3 else " "
        lab.append(rivi)
    # Aseta uloskäynti satunnaiseen paikkaan oikealle reunalle
    exit_y = random.randint(1, HEIGHT-2)
    lab[exit_y] = lab[exit_y][:WIDTH-1] + "E"
    return lab

labyrintti = luo_labyrintti()
x, y = 1, 1  # Pelaajan sijainti

def tulosta_labyrintti():
    os.system("cls" if os.name == "nt" else "clear")
    for j, rivi in enumerate(labyrintti):
        for i, merkki in enumerate(rivi):
            if i == x and j == y:
                print("P", end="")
            else:
                print(merkki, end="")
        print()

print("🧩 Satunnainen tekstilabyrintti")
print("Liiku nuolinäppäimillä ilman Enteriä. P = pelaaja, E = uloskäynti")
print("Windows: käytä nuolinäppäimiä. Linux/macOS: käytä nuolia.\n")

while True:
    tulosta_labyrintti()
    key = get_key()

    uusi_x, uusi_y = x, y

    # Nuolinäppäinten käsittely
    if os.name == "nt":  # Windows
        if key == b'H':  # Ylös
            uusi_y -= 1
        elif key == b'P':  # Alas
            uusi_y += 1
        elif key == b'K':  # Vasen
            uusi_x -= 1
        elif key == b'M':  # Oikea
            uusi_x += 1
    else:  # Linux/macOS
        if key == '\x1b[A':  # Ylös
            uusi_y -= 1
        elif key == '\x1b[B':  # Alas
            uusi_y += 1
        elif key == '\x1b[D':  # Vasen
            uusi_x -= 1
        elif key == '\x1b[C':  # Oikea
            uusi_x += 1

    # Tarkista seinä
    if labyrintti[uusi_y][uusi_x] != "#":
        x, y = uusi_x, uusi_y

    # Tarkista voitto
    if labyrintti[y][x] == "E":
        tulosta_labyrintti()
        print("\n🎉 Löysit uloskäynnin! Onneksi olkoon!")
        break
