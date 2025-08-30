import time
from threading import Thread, Lock
import sys

Lock = Lock()

def animate_text(text, delay=0.1):
    with Lock:
        for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def sing_lyric(lyric, delay, speed):
    time.sleep(delay)
    animate_text(lyric, speed)

def sing_song():
    lyrics = [
        ("lia ade nona makin gaga", 0.1),
        ("bikin kaka jadi suka", 0.1),
        ("dulu ade rambu kepang dua", 0.1),
        ("sekarang rambut merah-merah", 0.1),
        ("kaka lia ade tambah manis", 0.1),
        ("pulang rantau dari mana?", 0.1),
        ("adu ade nona jang terlalu pasang gaya depan kaka", 0.1),
        ("kaka jadi jatoe", 0.1),
        ("kaka tabola-bale lia ade nona e", 0.1),
    ]
    delay = [0.3, 2.5, 5.8, 9.5, 13.5, 15.5, 17.5, 18.5, 19.5]

Thread = []
for i in range(len(lyrics)):
    lyric, speed = lyric[i]
    t = Thread(target=sing_lyric, args=(lyric, delay[i], speed))
    Threads.append(t)
    t.start()
for thread in threads:
    thread.join()

sing_song()