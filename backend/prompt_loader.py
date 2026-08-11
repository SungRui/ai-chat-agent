import os


def load_prompt():

    path = os.path.join("prompts", "assistant.txt")

    with open(path, "r", encoding="utf-8") as f:
        return f.read()
