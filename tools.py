from llm import get_client

# Get Gemini client
client = get_client()

# Model name
MODEL = "gemini-3.5-flash"


def ask_gemini(prompt):
    """
    Sends a prompt to Gemini and returns the response.
    """

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"❌ Error: {str(e)}"


# -----------------------------------------------------
# Explain Code
# -----------------------------------------------------

def explain_code(code):

    prompt = f"""
You are an expert programming teacher.

Explain the following code.

Include:

1. What the code does
2. Line-by-line explanation
3. Time Complexity
4. Space Complexity
5. Improvements
6. Best Practices

Code:

{code}
"""

    return ask_gemini(prompt)


# -----------------------------------------------------
# Debug Code
# -----------------------------------------------------

def debug_code(code):

    prompt = f"""
You are an expert software debugger.

Analyze the following code.

Find:

1. Syntax errors
2. Logical errors
3. Runtime errors
4. Corrected code
5. Explanation of every bug

Code:

{code}
"""

    return ask_gemini(prompt)


# -----------------------------------------------------
# Convert Code
# -----------------------------------------------------

def convert_code(code, language):

    prompt = f"""
Convert the following code into {language}.

Requirements:

- Keep the same logic
- Write clean code
- Add comments
- Follow best practices

Code:

{code}
"""

    return ask_gemini(prompt)


# -----------------------------------------------------
# Optimize Code
# -----------------------------------------------------

def optimize_code(code):

    prompt = f"""
Optimize the following code.

Explain:

1. Current Performance
2. Better Algorithm
3. Memory Optimization
4. Clean Code Suggestions
5. Return Optimized Code

Code:

{code}
"""

    return ask_gemini(prompt)


# -----------------------------------------------------
# Generate Unit Tests
# -----------------------------------------------------

def generate_tests(code):

    prompt = f"""
Generate Python unittest test cases.

Include:

- Normal cases
- Edge cases
- Invalid input tests
- Complete unittest file

Code:

{code}
"""

    return ask_gemini(prompt)


# -----------------------------------------------------
# Code Review
# -----------------------------------------------------

def review_code(code):

    prompt = f"""
Act like a Senior Software Engineer.

Review the following code.

Give:

1. Readability Score (/10)
2. Performance Score (/10)
3. Maintainability Score (/10)
4. Bugs
5. Best Practices
6. Suggestions

Code:

{code}
"""

    return ask_gemini(prompt)


# -----------------------------------------------------
# Complexity Analyzer
# -----------------------------------------------------

def analyze_complexity(code):

    prompt = f"""
Analyze the following code.

Return:

1. Time Complexity
2. Space Complexity
3. Why?
4. Better approach (if possible)

Code:

{code}
"""

    return ask_gemini(prompt)


# -----------------------------------------------------
# AI Chat
# -----------------------------------------------------

def chat_with_ai(user_prompt):

    prompt = f"""
You are an AI Coding Assistant.

You help with:

- Python
- Java
- C++
- JavaScript
- SQL
- HTML
- CSS
- React
- Data Structures
- Algorithms
- Git
- Machine Learning
- Artificial Intelligence
- Debugging
- Code Review

Answer clearly with examples.

User Question:

{user_prompt}
"""

    return ask_gemini(prompt)