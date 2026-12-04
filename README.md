# Dev Journey GIF

Turn three learning milestones into a looping pixel-art banner for your GitHub profile. A black cat crosses cliffs under falling, syntax-highlighted code.

![Example developer journey](./example.gif)

## Quick start

Use Python 3.10 or later. No API key is needed.

```sh
python -m pip install -r requirements.txt
python generate.py example.yml --output dev-journey.gif
```

Copy `example.yml` and edit the nickname and three milestones. For each milestone, enter a skill and a brief description of what you learned. Use printable ASCII text, with up to 24 characters for the nickname, 20 for each skill and 32 for each lesson.

Add the GIF beside the README in your GitHub profile repository. Paste the Markdown printed by the script under your introduction and commit both files.

## Customize the art

The bundled art was made with ImageGen. Here are starting prompts for replacing the images.

- **Background** — Wide 3:1 pixel-art platformer at night. Three horizontal cliff tops at 64% canvas height, separated by two ravines. Distant mountains, no characters or text. Match the cliff edges in `assets/cliffs.png` to keep the jumps aligned.
- **Cat** — Transparent sprite sheet in a 3-column, 2-row grid. Draw the same black cat facing right in six poses: extended run, gathered run, crouch, airborne leap, landing and standing. Leave clear space between cells.

Replace `assets/cliffs.png` or `assets/black-cat.png` and run the script again.
