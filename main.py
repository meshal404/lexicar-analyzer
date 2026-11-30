import sys

from regex_to_nfa import regex_to_nfa
from nfa_to_dfa import combine, nfa_to_dfa
from simulator import tokenize

sys.stdout.reconfigure(errors="backslashreplace")

input_name = input("Enter the input file name: ").strip()
specs_name = input("Enter the specifications file name: ").strip()

try:
    with open(input_name, "r", encoding="utf-8") as file:
        text = file.read()
except FileNotFoundError:
    print(f"File not found: {input_name}")
    sys.exit(1)

nfas = []
priority = 0

try:
    with open(specs_name, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if line == "" or line.startswith("#"):
                continue

            parts = line.split(maxsplit=1)
            if len(parts) != 2:
                print(f"Spec error on line {line_number}: expected 'NAME REGEX', got '{line}'")
                sys.exit(1)

            token_name, regex = parts
            try:
                nfa = regex_to_nfa(regex, token_name, priority)
            except ValueError as error:
                print(f"Spec error on line {line_number} ({token_name}): {error}")
                sys.exit(1)

            nfas.append(nfa)
            priority += 1
except FileNotFoundError:
    print(f"File not found: {specs_name}")
    sys.exit(1)

if not nfas:
    print("Spec error: no token specifications found")
    sys.exit(1)

combined_nfa = combine(nfas)
dfa = nfa_to_dfa(combined_nfa)

print("Lexeme | Token | Position")

try:
    tokenize(dfa, text)
    print("Lexing Completed")
except ValueError as error:
    print(error)
