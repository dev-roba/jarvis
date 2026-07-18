from enum import Enum


class Route(Enum):
    CHAT = "chat"
    FILESYSTEM = "filesystem"
    TERMINAL = "terminal"
    GIT = "git"
    EDITOR = "editor"