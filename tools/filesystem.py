from pathlib import Path

from config import WORKSPACE


class FileSystemTool:
    def __init__(self):
        WORKSPACE.mkdir(exist_ok=True)

    def create_folder(self, name: str) -> str:
        folder = WORKSPACE / name

        if folder.exists():
            return f"Folder already exists:\n{folder}"

        folder.mkdir(parents=True)

        return f"Created folder:\n{folder}"

    def list_folders(self) -> str:
        folders = [p.name for p in WORKSPACE.iterdir() if p.is_dir()]

        if not folders:
            return "Workspace is empty."

        return "\n".join(folders)