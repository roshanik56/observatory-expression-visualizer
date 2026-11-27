import re

def tokenize(expression):
    pattern = r'\d+(?:\.\d+)?|[a-zA-Z_][a-zA-Z0-9_]*|[+\-*/()]'

    tokens = []
    position = 0

    while position < len(expression):

        if expression[position].isspace():
            position += 1
            continue

        match = re.match(pattern, expression[position:])

        if match:
            tokens.append(match.group())
            position += len(match.group())
        else:
            raise ValueError(
                f"Invalid token '{expression[position]}' "
                f"at position {position}"
            )

    return tokens