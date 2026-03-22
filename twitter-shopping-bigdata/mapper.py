mapper_code = r'''
import sys

for line in sys.stdin:
    line = line.strip().lower()
    words = line.split()   # nur einfache Zerlegung nach Leerzeichen

    for word in words:
        if word:
            print(f"{word}\t1")
'''

with open("mapper.py", "w", encoding="utf-8") as f:
    f.write(mapper_code)

print("mapper.py wurde erstellt.")