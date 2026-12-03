from pathlib import Path
import sys

def parse(tekst):
    return [[c == "#" for c in regel] for regel in tekst.splitlines()]

def deel1(kaart):
    x = len(kaart)
    y = len(kaart[0]) 
    total_part1 = 0
    for i in range(x):
        for j in range(y):
            if kaart[i][j]:
                max_size = min( x - i, y - j)
                for size in range(1, max_size):
                    if kaart[i][j + size ] and kaart[i + size ][j] and kaart[i + size ][j + size]:
                        total_part1 += 1 
    return total_part1

def deel2(kaart):
    x = len(kaart)
    y = len(kaart[0]) 
    total_part2 = 0
    def check_rotatie(kaart, x, y, size, rotatie):
        A = kaart[x][y + rotatie]
        B = kaart[x + rotatie][y + size]
        C = kaart[x + size][ y + size - rotatie]
        D = kaart[x + size - rotatie][y]
        return A and B and C and D
    
    for i in range(x):
        for j in range(y):
            max_size = min( x - i, y - j)
            for size in range(2, max_size):
                for d in range(1, size):
                    if check_rotatie(kaart, i, j, size, d):
                        total_part2 += 1
    return total_part2 + deel1(kaart)
    
VOORBEELDEN = {
    "test01.txt": (1, None),
    "test02.txt": (1, None),
    "test03.txt": (1, None),
    "test04.txt": (1, None),
    "test05.txt": (5, None),
    "test06.txt": (30, None),
    "test_rot.txt": (91, 196),
}

def test():
    for naam, (verwacht1, verwacht2) in VOORBEELDEN.items():
        kaart = parse(Path(naam).read_text())
        for deel, verwacht in [(deel1, verwacht1), (deel2, verwacht2)]:
            if verwacht is not None:
                uitkomst = deel(kaart)
                status = "OK" if uitkomst == verwacht else "FOUT"
                print(f"{status} {naam} {deel.__name__}: {uitkomst} (verwacht {verwacht})")

def main():
    test()
    naam = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    kaart = parse(Path(naam).read_text())
    print(f"deel 1: {deel1(kaart)}")
    print(f"deel 2: {deel2(kaart)}")

if __name__ == "__main__":
    main()