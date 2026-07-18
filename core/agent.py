from ai.brain import Brain
from core.router import Router
from core.routes import Route
from tools.filesystem import FileSystemTool


class Agent:
    def __init__(self):
        self.brain = Brain()
        self.router = Router()
        self.fs = FileSystemTool()

    def handle(self, prompt: str) -> str:
        route = self.router.route(prompt)

        if route is Route.CHAT:
            return self.brain.ask(prompt)

        if route is Route.FILESYSTEM:
            text = prompt.lower()

            if text.startswith("create folder"):
                name = prompt[len("create folder"):].strip()
                return self.fs.create_folder(name)

            if text.startswith("list folders"):
                return self.fs.list_folders()

            return "Filesystem command not recognized."

        return f"[{route.value.upper()}] Tool not implemented yet."