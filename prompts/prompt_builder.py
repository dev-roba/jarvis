from string import Template

from prompts.loader import PromptLoader


class PromptBuilder:
    """
    Builds prompts from templates.
    """

    def __init__(self, loader: PromptLoader):
        self.loader = loader

    def build(
        self,
        *,
        filename: str,
        request: str,
        tools: dict[str, dict[str, str]],
    ) -> str:

        template = self.loader.load(filename)

        tool_lines = []

        for tool, actions in tools.items():

            tool_lines.append(tool)

            for action, description in actions.items():
                tool_lines.append(
                    f"  - {action}: {description}"
                )

            tool_lines.append("")

        tool_text = "\n".join(tool_lines).strip()

        return Template(template).substitute(
            request=request,
            tools=tool_text,
        )