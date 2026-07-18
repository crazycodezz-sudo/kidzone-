"""
KidZone AI Engine

This is the main brain of the AI Buddy.

It decides whether a question should go to:
1. The Math Engine
2. The Knowledge Engine
3. A friendly fallback response
"""

from .math_engine import solve_math
from .knowledge import search_knowledge


def get_ai_response(question):
    """
    Returns the best answer for the student's question.
    """

    if not question.strip():
        return (
            "😊 Please type a question so I can help you learn!"
        )

    # -----------------------------
    # Try Mathematics First
    # -----------------------------

    math_answer = solve_math(question)

    if math_answer:
        return math_answer

    # -----------------------------
    # Try Knowledge Base
    # -----------------------------

    knowledge_answer = search_knowledge(question)

    if knowledge_answer:
        return knowledge_answer

    # -----------------------------
    # Friendly Fallback
    # -----------------------------

    return (
        "🤔 I'm still learning about that topic.\n\n"
        "Try asking me about:\n\n"
        "➕ Mathematics\n"
        "🌱 Science\n"
        "📖 English\n"
        "💻 Computers\n\n"
        "I'm always happy to help you learn! 😊"
    )