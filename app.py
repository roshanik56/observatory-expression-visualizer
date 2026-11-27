
import streamlit as st

st.title("Testing Original App")
st.write("The app script is executing!")
import io
from contextlib import redirect_stdout

from core.parser import infix_to_postfix
from core.tree import build_tree, display_tree
from core.evaluator import evaluate_tree

# Page settings
st.set_page_config(
    page_title="Observatory Expression Evaluator",
    page_icon="🔭",
    layout="wide"
)

# Title
st.title("🔭 The Observatory's Expression Evaluator")
st.write("Explore how mathematical expressions are parsed and evaluated.")

st.divider()

# Expression input
expression = st.text_input(
    "Enter your mathematical expression:",
    value="-(a + b) * 2 + 30 / 5"
)

# Variable input
variable_text = st.text_area(
    "Enter variable values (one per line):",
    value="a = 10\nb = 5",
    help="Example: a = 10, b = 5"
)

# Evaluate button
if st.button("🚀 Evaluate Expression", type="primary"):

    try:

        # Check expression length
        if len(expression) > 2000:
            raise ValueError("Expression is too long. Maximum 2000 characters.")

        # Convert variable input into dictionary
        variables = {}

        for line in variable_text.splitlines():

            if not line.strip():
                continue

            if "=" not in line:
                raise ValueError(
                    f"Invalid variable assignment: {line}"
                )

            name, value = line.split("=", 1)

            name = name.strip()
            value = value.strip()

            if not name.isidentifier():
                raise ValueError(
                    f"Invalid variable name: {name}"
                )

            variables[name] = float(value)

        # Step 1: Convert infix to postfix
        postfix, parser_trace = infix_to_postfix(expression)

        # Step 2: Build expression tree
        tree = build_tree(postfix)

        # Step 3: Evaluate expression tree
        calculation_trace = []

        result = evaluate_tree(
            tree,
            variables,
            calculation_trace
        )

        st.success("Expression evaluated successfully!")

        # Final result
        st.subheader("🎯 Final Result")
        st.metric("Answer", result)

        st.divider()

        # Postfix expression
        st.subheader("📝 Postfix Expression")
        st.code(" ".join(postfix))

        # Expression tree
        st.subheader("🌳 Expression Tree")

        tree_output = io.StringIO()

        with redirect_stdout(tree_output):
            display_tree(tree)

        st.code(tree_output.getvalue())

        # Calculation trace
        st.subheader("🧮 Calculation Steps")

        for step_number, step in enumerate(
            calculation_trace, start=1
        ):
            st.write(f"{step_number}. {step}")

        # Parser trace
        st.subheader("🔍 Parser Trace")

        st.dataframe(
            [
                {
                    "Token": item["token"],
                    "Stack": " ".join(item["stack"]),
                    "Output": " ".join(item["output"])
                }
                for item in parser_trace
            ],
            use_container_width=True
        )

    except (ValueError, ZeroDivisionError, IndexError) as error:

        st.error(f"Error: {error}")
