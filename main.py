from regex_to_nfa import regex_to_nfa
from nfa_to_dfa import combine, nfa_to_dfa
from simulator import tokenize


def read_file(name):
    try:
        with open(name, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"File not found: {name}")
        return None


def build_dfa(specs_text):
    nfas = []
    priority = 0
    line_number = 0

    for line in specs_text.split("\n"):
        line_number += 1
        line = line.strip()

        if line == "" or line.startswith("#"):
            continue

        parts = line.split(maxsplit=1)
        if len(parts) != 2:
            print(f"Spec error on line {line_number}: expected 'NAME REGEX', got '{line}'")
            return None

        token_name = parts[0]
        regex = parts[1]

        try:
            nfa = regex_to_nfa(regex, token_name, priority)
        except ValueError as error:
            print(f"Spec error on line {line_number} ({token_name}): {error}")
            return None

        nfas.append(nfa)
        priority += 1

    if len(nfas) == 0:
        print("Spec error: no token specifications found")
        return None

    combined_nfa = combine(nfas)
    return nfa_to_dfa(combined_nfa)


def main():
    input_name = input("Enter the input file name: ").strip()
    specs_name = input("Enter the specifications file name: ").strip()

    text = read_file(input_name)
    if text is None:
        return

    specs_text = read_file(specs_name)
    if specs_text is None:
        return

    dfa = build_dfa(specs_text)
    if dfa is None:
        return

    print("Lexeme | Token | Position")

    try:
        tokenize(dfa, text)
        print("Lexing Completed")
    except ValueError as error:
        print(error)


main()
