from pathlib import Path

from agents.llm import research_llm


OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def researcher(state):

    prompt = f"""
    Research:

    {state['query']}

    Give requirements only.
    """

    result = research_llm.invoke(prompt)

    with (OUTPUT_DIR / "researcher-output.md").open("a", encoding="utf-8") as output_file:
        output_file.write(f"\n\n## Run\n\n{result.content}\n\n---\n")

    return {
        "research": result.content
    }