from pathlib import Path


class PromptLoader:
    """
    Loads prompt templates from disk.
    """

    def __init__(self, prompt_directory: Path):
        self.prompt_directory = prompt_directory

    def load(self, filename: str) -> str:
        path = self.prompt_directory / filename

        if not path.exists():
            raise FileNotFoundError(
                f"Prompt '{filename}' does not exist."
            )

        return path.read_text(encoding="utf-8")