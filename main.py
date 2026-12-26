import os

TEXT = "dad i got the job in jakarta, the one i told you about before we stopped talking, and you're still the first person i want to tell."

assert 1 <= len(TEXT) <= 240

out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
with open(out, "w", encoding="utf-8") as f:
    f.write(TEXT)
