import sys
import time

def printLyrics():
    lines = [
        ("I wanna da - \U0001F3B6 ", 0.06),
        ("I wanna dance in the lights \u2728", 0.05),
        ("I wanna ro- ", 0.07),
        ("I wanna rock your body \U0001F483\U0001F57A", 0.08),
        ("I wanna go \U0001F697", 0.08),
        ("I wanna go for a ride \U0001F680", 0.068),
        ("Hop in the music and ", 0.07),
        ("Rock your body \U0001F4A5",0.08),
        ("Rock that body \U0001F50A", 0.069),
        ("come on, come on \U0001F64C ", 0.069),
        ("Rock that body \U0001F3B5 ",0.05),
        ("((Rock your body)) \U0001F3A7",0.03),
        ("Rock that body \U0001F525",0.049),
        ("come on , come on \U0001F64C",0.035),
        ("Rock that body \U0001F3B6",0.08),
    ]
    delays_after_line = [0.5] * len(lines)
    for i, (line, char_delay) in enumerate(lines):
        for char in line:
                print(char, end="", flush=True)
                time.sleep(char_delay)
        print()
        time.sleep(delays_after_line[i])
if __name__ == "__main__" :
    printLyrics()