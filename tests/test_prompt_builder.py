from prompts.loader import PromptLoader
from prompts.prompt_builder import PromptBuilder

from config import PROMPTS_DIR, PLANNER_PROMPT


def test_prompt_builder():

    loader = PromptLoader(PROMPTS_DIR)

    builder = PromptBuilder(loader)

    prompt = builder.build(
        filename=PLANNER_PROMPT,
        request="Create folder portfolio",
        tools={
            "filesystem": {
                "create_folder": "Create a folder.",
                "list_directory": "List directory contents.",
            }
        },
    )

    assert "Create folder portfolio" in prompt

    assert "filesystem" in prompt

    assert "create_folder" in prompt