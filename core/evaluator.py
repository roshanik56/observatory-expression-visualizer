def evaluate_tree(node, variables, trace):
    # If the node is a number
    if node.left is None and node.right is None:

        try:
            return float(node.value)

        except ValueError:
            # It must be a variable
            if node.value not in variables:
                raise ValueError(
                    f"Undefined variable '{node.value}'"
                )

            return variables[node.value]

    # Unary minus
    if node.value == "NEG":
        value = evaluate_tree(node.left, variables, trace)
        result = -value

        trace.append(f"NEG({value}) = {result}")
        return result

    # Evaluate left and right subtrees first
    left = evaluate_tree(node.left, variables, trace)
    right = evaluate_tree(node.right, variables, trace)

    # Perform operation
    if node.value == "+":
        result = left + right

    elif node.value == "-":
        result = left - right

    elif node.value == "*":
        result = left * right

    elif node.value == "/":
        if right == 0:
            raise ZeroDivisionError("Division by zero")

        result = left / right

    trace.append(f"{left} {node.value} {right} = {result}")

    return result