from regex_to_nfa import regex_to_nfa
from nfa_to_dfa import combine, nfa_to_dfa
from simulator import tokenize

input_name = input("Enter the input file name: ")
specs_name = input("Enter the specifications file name: ")

with open(input_name, "r") as file:
    text = file.read()

nfas = []
priority = 0

with open(specs_name, "r") as file:
    for line in file:
        line = line.rstrip("\n")

        if line.strip() != "" and not line.lstrip().startswith("#"):
            token_name, regex = line.split(maxsplit=1)
            nfa = regex_to_nfa(regex, token_name, priority)
            nfas.append(nfa)
            priority += 1

combined_nfa = combine(nfas)
dfa = nfa_to_dfa(combined_nfa)

print("Lexeme | Token | Position")

try:
    tokenize(dfa, text)
    print("Lexing Completed")
except ValueError as error:
    print(error)
