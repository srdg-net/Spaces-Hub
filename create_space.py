#!/usr/bin/env python3

import argparse
import json
import re
from pathlib import Path


SPACE_TEMPLATE = '''import gradio as gr


def greet(name):
    """Return a friendly greeting."""
    return f"Hello, {name or 'world'}!"


demo = gr.Interface(
    fn=greet,
    inputs=gr.Textbox(label="Your name", placeholder="Ada"),
    outputs=gr.Textbox(label="Greeting"),
    title="Hello World",
    description="A small Gradio Space to start experimenting with.",
)


if __name__ == "__main__":
    # Please DO NOT CHANGE the theme and share arguments below.
    demo.launch(theme=gr.themes.Monochrome(), share=False)
'''


def python_name(value: str, label: str) -> str:
    """Convert a user-provided name into a safe, readable directory name."""
    name = re.sub(r"[^A-Za-z0-9_-]+", "-", value.strip()).strip("-_").lower()
    if not name:
        raise ValueError(f"{label} must contain letters or numbers")
    if name[0].isdigit():
        name = f"{name}"
    return name


def create_space(username: str, space_name: str) -> Path:
    username = python_name(username, "Username")
    space_name = python_name(space_name, "Space name")
    space_path = Path("spaces") / username / space_name

    if space_path.exists():
        raise FileExistsError(f"Space already exists: {space_path}")

    space_path.mkdir(parents=True)
    (space_path / "__main__.py").write_text(SPACE_TEMPLATE, encoding="utf-8")
    config = {
        "name": space_name.replace("-", " ").title(),
        "id": f"{space_name}-1",
        "description": "A new Gradio Space.",
        "version": "1.0.0",
        "author": username,
    }
    (space_path / "config.json").write_text(
        json.dumps(config, indent=2) + "\n", encoding="utf-8"
    )
    return space_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a new Gradio Space.")
    parser.add_argument("username", nargs="?", help="Owner name")
    parser.add_argument("space_name", nargs="?", help="Space name")
    args = parser.parse_args()

    username = args.username or input("Username: ")
    space_name = args.space_name or input("Space name: ")
    try:
        path = create_space(username, space_name)
    except (ValueError, FileExistsError) as error:
        parser.error(str(error))

    print(f"Created {path}")
    print(f"Launch it with: python3 {path}")


if __name__ == "__main__":
    main()