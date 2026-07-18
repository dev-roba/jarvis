from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent

PROMPTS_DIR = PROJECT_ROOT / "prompts"

PLANNER_PROMPT = "planner_v1.txt"

OLLAMA_URL = "http://127.0.0.1:11434"

MODEL_NAME = "gemma3:4b"

REQUEST_TIMEOUT = 60