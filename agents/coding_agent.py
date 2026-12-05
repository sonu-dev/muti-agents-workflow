from pathlib import Path

from agents.llm import coding_llm


OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def coder(state):

    prompt = f"""
    Create code from:

    {state['research']}
    """

    result = coding_llm.invoke(prompt)

    with (OUTPUT_DIR / "coder-output.md").open("a", encoding="utf-8") as output_file:
        output_file.write(f"\n\n## Run\n\n{result.content}\n\n---\n")

    return {
        "code": result.content
    }