from core.parser import infix_to_postfix
from core.tree import build_tree, display_tree
from core.evaluator import evaluate_tree

# Input expression
expression = "-(a + b) * 2 + 30 / 5"

# Variable values
variables = {
    "a": 10,
    "b": 5
}

try:
    # Step 1: Convert infix to postfix
    postfix, parser_trace = infix_to_postfix(expression)

    # Step 2: Build expression tree
    tree = build_tree(postfix)

    # Step 3: Evaluate the tree
    calculation_trace = []
    result = evaluate_tree(tree, variables, calculation_trace)

    # Display results
    print("=" * 40)
    print("OBSERVATORY EXPRESSION EVALUATOR")
    print("=" * 40)

    print("\nExpression:", expression)
    print("Variables:", variables)

    print("\nPostfix:", " ".join(postfix))

    print("\n--- Expression Tree ---")
    display_tree(tree)

    print("\n--- Calculation Trace ---")
    for step in calculation_trace:
        print(step)

    print("\nFinal Result:", result)

except (ValueError, ZeroDivisionError) as error:
    print("\nError:", error)