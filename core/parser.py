from core.tokenizer import tokenize

PRECEDENCE = {
    "+": 1,
    "-": 1,
    "*": 2,
    "/": 2,
    "NEG": 3
}


def is_operand(token):
    return token.replace(".", "", 1).isdigit() or (
        token[0].isalpha() or token[0] == "_"
    )


def infix_to_postfix(expression):
    tokens = tokenize(expression)

    output = []
    stack = []
    trace = []

    expect_operand = True

    for token in tokens:

        if is_operand(token):
            if not expect_operand:
                raise ValueError(
                    f"Unexpected operand '{token}'"
                )

            output.append(token)
            expect_operand = False

        elif token == "(":
            if not expect_operand:
                raise ValueError(
                    "Missing operator before '('"
                )

            stack.append(token)
            expect_operand = True

        elif token == ")":
            if expect_operand:
                raise ValueError(
                    "Empty parentheses or missing operand"
                )

            while stack and stack[-1] != "(":
                output.append(stack.pop())

            if not stack:
                raise ValueError(
                    "Unmatched closing parenthesis ')'"
                )

            stack.pop()  # Remove '('

            expect_operand = False

        else:
            # Identify unary minus
            if token == "-" and expect_operand:
                token = "NEG"

            elif expect_operand:
                raise ValueError(
                    f"Unexpected operator '{token}'"
                )

            current_precedence = PRECEDENCE[token]

            while stack and stack[-1] != "(":

                top_precedence = PRECEDENCE[stack[-1]]

                if top_precedence > current_precedence:
                    output.append(stack.pop())

                elif (
                    top_precedence == current_precedence
                    and token != "NEG"
                ):
                    output.append(stack.pop())

                else:
                    break

            stack.append(token)
            expect_operand = True

        trace.append({
            "token": token,
            "stack": stack.copy(),
            "output": output.copy()
        })

    if expect_operand and tokens:
        raise ValueError("Expression ends with an operator")

    while stack:
        if stack[-1] == "(":
            raise ValueError("Missing closing parenthesis ')'")

        output.append(stack.pop())

    return output, trace