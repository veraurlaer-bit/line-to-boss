import os

line = "Thanks for the 2:13am 'quick question': I fixed it by 3, then watched you present it at 9 as your overnight insight \u2014 you owe me sleep and a byline."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
