from rich import print
import sys
from time import sleep

lyrics = [
    ("I just wanna be your sweetheart", 0.06),
    ("Fucking come here, give me your heart", 0.1),
    ("Just you and me to infinity", 0.08),
    ("I can't fucking breathe, too much ecstacy", 0.1),
    ("Kiss me on the lips, choke me on the floor", 0.08),
    ("Drag me around, push me right against your door", 0.08),
    ("I'm your little doll, come and play with me", 0.08),
    ("Dyeing all my hair, we could be in the scene", 0.07),
    ("Lights out, you don't tap out", 0.1),
    ("You're so crazy, manipulate me", 0.08),
    ("Fucking chase me, fucking break me", 0.09),
    ("You're my everything, please just r- me", 0.1),
    ("I just wanna be your sweetheart", 0.08),
]

delays = [0.85, 0.75, 0.9, 1, 0.8, 0.6, 0.4, 0.7, 0.7, 0.4, 0.4, 0.4]
def print_lyrics():
    sleep(0.2)
    for i, (line, char_delay) in enumerate(lyrics):
        for char in line:
            print(f"[pale_turquoise3]{char}[/pale_turquoise3]", end='', flush=True)
            sys.stdout.flush()
            sleep(char_delay)
        print()
        if i < len(delays):
            sleep(delays[i])

print_lyrics() 