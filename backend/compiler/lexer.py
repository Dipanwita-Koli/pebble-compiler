
KEYWORDS = {"let", "print", "if", "else"}

SINGLE_CHAR_TOKENS = {
    "+": "PLUS",
    "-": "MINUS",
    "*": "MULTIPLY",
    "/": "DIVIDE",
    "=": "ASSIGN",
    "(": "LPAREN",
    ")": "RPAREN",
    "{": "LBRACE",
    "}": "RBRACE",
    ";": "SEMICOLON",
    ">": "GREATER",
    "<": "LESS",
}


DOUBLE_CHAR_TOKENS = {
    ">=": "GREATER_EQUAL",
    "<=": "LESS_EQUAL",
    "==": "EQUAL",
    "!=": "NOT_EQUAL",
}


def tokenize(source_code):
    tokens = []
    i = 0
    line = 1
    column = 1

    while i < len(source_code):
        char = source_code[i]

        # Ignore spaces and tabs
        if char in " \t\r":
            i += 1
            column += 1
            continue

        # Handle new lines
        if char == "\n":
            i += 1
            line += 1
            column = 1
            continue

        # Handle numbers
        if char.isdigit():
            start = i
            start_column = column

            while i < len(source_code) and source_code[i].isdigit():
                i += 1
                column += 1

            if (
                i < len(source_code)
                and source_code[i] == "."
                and i + 1 < len(source_code)
                and source_code[i + 1].isdigit()
            ):
                i += 1
                column += 1

                while i < len(source_code) and source_code[i].isdigit():
                    i += 1
                    column += 1

            value = source_code[start:i]

            tokens.append({
                "type": "NUMBER",
                "value": value,
                "line": line,
                "column": start_column
            })
            continue

        # Handle identifiers and keywords
        if char.isalpha() or char == "_":
            start = i
            start_column = column

            while (
                i < len(source_code)
                and (source_code[i].isalnum() or source_code[i] == "_")
            ):
                i += 1
                column += 1

            value = source_code[start:i]

            token_type = (
                "KEYWORD" if value in KEYWORDS else "IDENTIFIER"
            )

            tokens.append({
                "type": token_type,
                "value": value,
                "line": line,
                "column": start_column
            })
            continue

        # Handle two-character operators
        two_chars = source_code[i:i + 2]

        if two_chars in DOUBLE_CHAR_TOKENS:
            tokens.append({
                "type": DOUBLE_CHAR_TOKENS[two_chars],
                "value": two_chars,
                "line": line,
                "column": column
            })

            i += 2
            column += 2
            continue

        # Handle single-character operators and symbols
        if char in SINGLE_CHAR_TOKENS:
            tokens.append({
                "type": SINGLE_CHAR_TOKENS[char],
                "value": char,
                "line": line,
                "column": column
            })

            i += 1
            column += 1
            continue

        raise SyntaxError(
            f"Invalid character '{char}' at line {line}, column {column}"
        )

    tokens.append({
        "type": "EOF",
        "value": None,
        "line": line,
        "column": column
    })

    return tokens
