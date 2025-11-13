from pathlib import Path

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE_4 = CURRENT_FOLDER / "demo_input_4.txt"
DEMO_INPUT_FILE_5 = CURRENT_FOLDER / "demo_input_5.txt"
DEMO_INPUT_FILE_6 = CURRENT_FOLDER / "demo_input_6.txt"
DEMO_INPUT_FILE_7 = CURRENT_FOLDER / "demo_input_7.txt"
DEMO_INPUT_FILE_8 = CURRENT_FOLDER / "demo_input_8.txt"

with open(INPUT_FILE) as f:
    digits = [int(digit) for digit in f.readline()]

total = 0
offset = len(digits) // 2
for first, second in zip(digits, digits[offset:] + digits[:offset]):
    if first == second:
        total += first
print(total)
