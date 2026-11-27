class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

def build_tree(postfix):
    stack = []

    for token in postfix:

        # If token is an operand
        if token not in ["+", "-", "*", "/", "NEG"]:
            stack.append(Node(token))

        # If token is unary minus
        elif token == "NEG":
            child = stack.pop()
            stack.append(Node("NEG", left=child))

        # If token is a binary operator
        else:
            right = stack.pop()
            left = stack.pop()

            new_node = Node(token, left, right)
            stack.append(new_node)

    return stack.pop()

def display_tree(node, level=0, prefix="Root: "):
    if node is None:
        return

    print(" " * (level * 4) + prefix + node.value)

    if node.left:
        display_tree(node.left, level + 1, "L--- ")

    if node.right:
        display_tree(node.right, level + 1, "R--- ")