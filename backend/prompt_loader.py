import os


def load_prompt(folder, file):

    path = os.path.join(folder, file)

    with open(path, "r", encoding="utf-8") as f:
        return f.read()
