import os

OUT = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
LINE = "My GPS rerouted me through a parade, a funeral, and a man selling mangoes from a shopping cart."

with open(OUT, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
