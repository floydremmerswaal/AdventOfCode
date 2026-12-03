from pathlib import Path
import sys

def parse(tekst):
    return list(tekst)

tape = "roygbv"

def deel1(input):
    total = 0
    current = "r"
    for letter in input:
        idx = tape.find(current)
        i = tape.find(letter)
        change = (i - idx) % 6
        total += 6 if change == 0 else change
        current = letter
    
    return total

def deel2(input):
    def sort(color):
        # dit kan vast mooier
        if color == "r":
            return 0
        return 10 - tape.find(color)

    sorted_input = sorted(input, key=sort)
    
    return deel1(sorted_input)
    
VOORBEELDEN = {
    "test01.txt": (11, None),
    "test02.txt": (30, None),
    "test03.txt": (35, None),
    "test04.txt": (None, 33),
    "test05.txt": (None, 55),
    "test06.txt": (None, 103),
    "test07.txt": (None, 32),
}

def test():
    for naam, (verwacht1, verwacht2) in VOORBEELDEN.items():
        input = parse(Path(naam).read_text())
        for deel, verwacht in [(deel1, verwacht1), (deel2, verwacht2)]:
            if verwacht is not None:
                uitkomst = deel(input)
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