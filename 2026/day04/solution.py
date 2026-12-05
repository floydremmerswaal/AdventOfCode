from pathlib import Path
from itertools import product
import fnmatch
import sys

def parse(instructions):
    return instructions.splitlines()

def check(target, instruction):
    total_string = instruction
    
    while len(total_string) < len(target):
        total_string += instruction
        
    if fnmatch.fnmatch(total_string, f"*{target}*"):
        return True
    
    return False

# left as my shameful first implementation
def handle_all_options(target, letters, i):
    perms = product(letters, repeat = i)
    for perm in perms:
        perm_str = ''.join(perm)
        if check(target, perm_str):
            return True
    return False

def deel1(barcodes: list[str]):
    total = 0
    
    for barcode in barcodes:
        non_q = list(set([letter for letter in barcode if letter.isalpha()]))
        if len(non_q) == 0 or len(non_q) == 1:
            total += 1
            continue
        for i in range(len(non_q), len(barcode) + 1):
            if handle_all_options_2(barcode, i):
                total += i
                break
            
    return total

def handle_all_options_2(target, i):
    for start in range(i):
        letters = set(target[start::i])
        letter_count = len(letters)
        if ("?" in letters and letter_count == 2) or letter_count == 1:
            continue
        return False
    return True


def deel2(barcodes: list[str]):
    barcode = "".join(barcodes)

    non_q = list(set([letter for letter in barcode if letter.isalpha()]))
    for i in range(len(non_q), len(barcode) + 1):
        if handle_all_options_2(barcode, i):
            return i
    
VOORBEELDEN = {
    "test01.txt": (3, None),
    "test02.txt": (2, None),
    "test03.txt": (5, None),
    "test04.txt": (4, None),
    "test05.txt": (1, None),
    "test06.txt": (1, None),
    "test07.txt": (None, 16),
    "test.txt": (16, None),
}

def test():
    for naam, (verwacht1, verwacht2) in VOORBEELDEN.items():
        instructions = parse(Path(naam).read_text())
        for deel, verwacht in [(deel1, verwacht1), (deel2, verwacht2)]:
            if verwacht is not None:
                uitkomst = deel(instructions)
                status = "OK" if uitkomst == verwacht else "FOUT"
                print(f"{status} {naam} {deel.__name__}: {uitkomst} (verwacht {verwacht})")

def main():
    test()
    naam = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    barcodes = parse(Path(naam).read_text())
    print(f"deel 1: {deel1(barcodes)}")
    print(f"deel 2: {deel2(barcodes)}")

if __name__ == "__main__":
    main()