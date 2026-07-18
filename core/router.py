from core.routes import Route


FILESYSTEM_KEYWORDS = (
    "create folder",
    "make folder",
    "create file",
    "read file",
    "write file",
    "delete file",
    "rename file",
    "move file",
    "copy file",
    "list folders",
)

TERMINAL_KEYWORDS = (
    "run ",
    "execute ",
    "python ",
    "cargo ",
    "npm ",
    "pip ",
)

GIT_KEYWORDS = (
    "commit",
    "push",
    "pull",
    "merge",
    "branch",
    "checkout",
)

EDITOR_KEYWORDS = (
    "edit",
    "rewrite",
    "refactor",
    "fix code",
)


class Router:
    def route(self, prompt: str) -> Route:
        text = prompt.lower()

        if any(k in text for k in FILESYSTEM_KEYWORDS):
            return Route.FILESYSTEM

        if any(k in text for k in TERMINAL_KEYWORDS):
            return Route.TERMINAL

        if any(k in text for k in GIT_KEYWORDS):
            return Route.GIT

        if any(k in text for k in EDITOR_KEYWORDS):
            return Route.EDITOR

        return Route.CHAT