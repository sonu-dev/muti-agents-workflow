from pathlib import Path

from agents.llm import review_llm


OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def reviewer(state):

    prompt = f"""
    Review this code.

    {state['code']}

    Find bugs.
    """

    result = review_llm.invoke(prompt)

    with (OUTPUT_DIR / "reviewer-output.md").open("a", encoding="utf-8") as output_file:
        output_file.write(f"\n\n## Run\n\n{result.content}\n\n---\n")

    return {
        "review": result.content
    }