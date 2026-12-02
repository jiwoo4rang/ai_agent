from openai import OpenAI

from app.config import MODEL_NAME


def ask(question: str, instructions: str) -> str:
    response = OpenAI().responses.create(
        model=MODEL_NAME,
        instructions=instructions,
        input=question,
    )
    return response.output_text
