import os
import random
import sys
from collections import deque

# --- Näppäinten luku alustasta riippuen ---
if os.name == "nt":  # Windows
    import msvcrt
    def get_key():
        key = msvcrt.getch()
        if key == b'\xe0' or key == b'\x00':
            key = msvcrt.getch()
            return key.decode()
        return key.decode()
else:  # Linux/macOS
    import tty, termios
    def get_key():
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            key = sys.stdin.read(1)
            if key == '\x1b':  # ESC-sekvenssi
                key += sys.stdin.read(2)
            return key
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

# --- Labyrintin generointi BFS-varmistuksella (aina ratkaistava) ---
def luo_labyrintti(w, h):
    while True:
        lab = []
        for y in range(h):
            rivi = ""
            for x in range(w):
                if x == 0 or y == 0 or x == w-1 or y == h-1:
                    rivi += "#"
                elif x == 1 and y == 1:
                    rivi += " "  # KORJAUS: Aloituspaikka aina tyhjä!
                else:
                    rivi += "#" if random.random() < 0.3 else " "
            lab.append(rivi)
        exit_y = random.randint(1, h-2)
        lab[exit_y] = lab[exit_y][:w-1] + "E"

        # Tarkista että reitti on olemassa
        if onko_ratkaistavissa(lab, (1,1)):
            return lab

def onko_ratkaistavissa(lab, alku):
    w, h = len(lab[0]), len(lab)
    queue = deque([alku])
    visited = set([alku])
    while queue:
        x, y = queue.popleft()
        if lab[y][x] == "E":
            return True
        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            nx, ny = x+dx, y+dy
            if 0 <= nx < w and 0 <= ny < h and (nx,ny) not in visited:
                if lab[ny][nx] != "#":
                    visited.add((nx,ny))
                    queue.append((nx,ny))
    return False

# --- Pääpeli ---
WIDTH, HEIGHT = 21, 13
labyrintti = luo_labyrintti(WIDTH, HEIGHT)
x, y = 1, 1

def tulosta_labyrintti():
    os.system("cls" if os.name == "nt" else "clear")
    for j, rivi in enumerate(labyrintti):
        for i, merkki in enumerate(rivi):
            if i == x and j == y:
                print("P", end="")
            else:
                print(merkki, end="")
        print()
    print("\nESC = Poistu | Nuolinäppäimet = Liiku")

print("🧩 Tekstilabyrintti (ratkaistava!) 🧩")

while True:
    tulosta_labyrintti()
    key = get_key()

    uusi_x, uusi_y = x, y

    # ESC-poistuminen (KORJAUS: poistettu '\x1b[A' joka on YLÖS-nuoli!)
    if key == '\x1b' and os.name != 'nt':
        print("\nPeli suljetaan...")
        break
    if os.name == "nt" and key == '\x1b':
        print("\nPeli suljetaan...")
        break

    # Nuolinäppäimet
    if os.name == "nt":
        if key == 'H':  # ylös
            uusi_y -= 1
        elif key == 'P':  # alas
            uusi_y += 1
        elif key == 'K':  # vasen
            uusi_x -= 1
        elif key == 'M':  # oikea
            uusi_x += 1
    else:
        if key == '\x1b[A':  # ylös
            uusi_y -= 1
        elif key == '\x1b[B':  # alas
            uusi_y += 1
        elif key == '\x1b[D':  # vasen
            uusi_x -= 1
        elif key == '\x1b[C':  # oikea
            uusi_x += 1

    # Seinä- ja voitontarkistus
    if labyrintti[uusi_y][uusi_x] != "#":
        x, y = uusi_x, uusi_y
        if labyrintti[y][x] == "E":
            tulosta_labyrintti()
            print("\n🎉 Löysit uloskäynnin! Onneksi olkoon!")
            break
