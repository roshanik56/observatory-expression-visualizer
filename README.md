# 🔭 The Observatory's Expression Evaluator

An interactive mathematical expression parser and evaluator built with **Python and Streamlit**. It converts mathematical expressions into postfix notation, constructs an expression tree, and evaluates the expression while displaying the intermediate steps.

## 🚀 Live Demo

**[Try the Expression Evaluator](https://observatory-expression-visualizer-eqtnfa3yecosec3lyw7ead.streamlit.app/)**

## 📌 About the Project

The Observatory's Expression Evaluator demonstrates how mathematical expressions are processed internally by a computer. Instead of relying on Python's `eval()`, the project implements its own tokenization, parsing, expression-tree construction, and evaluation logic.

Users can enter expressions with variables and explore how the evaluator processes them step by step.

## ✨ Features

- Mathematical expression input
- Variable assignment and substitution
- Infix-to-postfix conversion
- Operator precedence and parentheses handling
- Unary minus support
- Expression tree construction and visualization
- Step-by-step calculation trace
- Parser trace showing stack and output changes
- Error handling for invalid expressions, undefined variables, and division by zero
- Interactive web interface built using Streamlit

## 🧮 Example

**Input expression:**

```text
-(a + b) * 2
```

**Variables:**

```text
a = 10
b = 5
```

**Postfix expression:**

```text
a b + NEG 2 *
```

**Calculation:**

```text
10 + 5 = 15
NEG(15) = -15
-15 * 2 = -30
```

**Final result: `-30`**

## ⚙️ How It Works

The project follows a multi-stage expression-processing pipeline:

1. **Tokenizer** – Converts the input expression into tokens.
2. **Parser** – Converts infix notation into postfix notation using operator precedence and a stack.
3. **Expression Tree Builder** – Builds a tree representation from the postfix expression.
4. **Evaluator** – Traverses the expression tree and calculates the result.
5. **Trace Generator** – Displays parser and calculation steps for understanding the evaluation process.

## 🛠️ Tech Stack

- **Python**
- **Streamlit**
- **Stack-based expression parsing**
- **Expression trees**
- **Git & GitHub**

## 📂 Project Structure

```text
observatory-expression-visualizer/
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
│
├── core/
│   ├── tokenizer.py
│   ├── parser.py
│   ├── tree.py
│   ├── evaluator.py
│   └── errors.py
│
└── tests/
    └── test_evaluator.py
```

## 💻 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/roshanik56/observatory-expression-visualizer.git
```

### 2. Navigate to the project directory

```bash
cd observatory-expression-visualizer
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

The app will open locally in your browser.

## 🎯 Project Objective

The goal of this project is to explore fundamental concepts in data structures and algorithms, including stacks, parsing, operator precedence, expression trees, and recursive evaluation, through an interactive application.

## 👩‍💻 Author

**Roshani K.**

## 🔗 Links

- **GitHub Repository:** [Observatory Expression Evaluator](https://github.com/roshanik56/observatory-expression-visualizer)
- **Live Application:** [Open the evaluator](https://observatory-expression-visualizer-eqtnfa3yecosec3lyw7ead.streamlit.app/)
