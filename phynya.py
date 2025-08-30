import time
from threading import Thread, Lock
import sys

lock = Lock()

def animate_text(text, delay=0.1):
    with lock:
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
        ("kaka ta bolabale", 0.1),
        ("lia ade nona e", 0.1),
        ("su makin menyala e", 0.13),
        ("kaka hati susahe", 0.13),
        ("ade bikin kaka mete", 0.11),
        ("tidur malam bola bale", 0.11),
        ("sejak kaka liat ade", 0.11),

    ]
    delays = [0.1, 0.3, 0.5, 0.7, 0.8, 0.85, 0.95]
    
    threads = []
    for i in range(len(lyrics)):
        lyric, speed = lyrics[i]
        t = Thread(target=sing_lyric, args=(lyric, delays[i], speed))
        threads.append(t)
        t.start()
    
    for thread in threads:
        thread.join()

if __name__ == "__main__":
    sing_song()