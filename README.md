# Spaces Hub

Spaces Hub stores code deployed to Z Spaces. Each Space lives at
`spaces/<username>/<space-name>/` and has a `__main__.py` entry point.

## Quick start

```bash
bash setup.sh
source .venv/bin/activate
python3 spaces/srdg/hello-world
```

Open the local Gradio URL printed in the terminal, then upload an image to
view its red, green, and blue channels.

## Create a Space

```bash
python3 create_space.py YOUR_USERNAME YOUR_SPACE_NAME
python3 spaces/YOUR_USERNAME/YOUR_SPACE_NAME
```

Names are cleaned into readable directory names, and the command refuses to
overwrite an existing Space. You can also run `python3 create_space.py` and
answer the two prompts.

