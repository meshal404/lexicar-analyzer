def tokenize(dfa, text):
    token_list = []
    start = 0
    line = 1
    column = 1

    while start < len(text):
        state = dfa.start
        cursor = start
        last_match = None

        while cursor < len(text):
            next_state = dfa.step(state, text[cursor])

            if next_state is None or next_state == dfa.dead:
                break

            state = next_state
            cursor += 1

            if state in dfa.accept:
                token_name, _ = dfa.accept[state]
                last_match = (cursor, token_name) # Remember the longest valid match so far.

        if last_match is None:
            raise ValueError(f"Lexing Error: {text[start]!r} at line {line}, column {column}")

        end, token_name = last_match
        lexeme = text[start:end]

        if token_name != "WS":
            token_list.append((lexeme, token_name, line, column))
            print(f"{lexeme} | {token_name} | Line {line}, col {column}")

        for ch in lexeme:
            if ch == "\n":
                line += 1
                column = 1
            else:
                column += 1

        start = end # Resume at the end of the last valid match, even if cursor went farther.

    return token_list   
