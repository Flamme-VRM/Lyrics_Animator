from rich import print
import sys
from time import sleep

lyrics = [
    ("I just wanna be your sweetheart", 0.09),
    ("Fucking come here, give me your heart", 0.09),
    ("Just you and me to infinity", 0.09),
    ("I can't fucking breathe, too much ecstasy", 0.09),
    ("Piercing on your lip, it's perfect", 0.09),
    ("Never seen another girl this perfect", 0.09),
    ("Sticking out your tongue for the picture", 0.09),
    ("You're so pretty, you're so popular", 0.09),
    ("I just wanna be your sweetheart", 0.09),
    ("Fucking come here, give me your heart", 0.09),
    ("Just you and me to infinity", 0.09),
    ("I can't fucking breathe, too much ecstasy", 0.09),
]

def print_lyrics(lyrics):
    for line, delay in lyrics:
        print(line)
        sleep(delay)