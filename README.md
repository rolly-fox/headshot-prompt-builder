# Headshot Prompt Builder

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-active-success)
![Made with Love](https://img.shields.io/badge/made%20with-%E2%9D%A4-red)

A small Python tool that generates structured, reusable prompts for professional-style headshots (Bond-inspired, broadcast-friendly, logo-aware).


## Example Output

Here’s the kind of vibe this prompt is designed to support:

> _Tip: place an example image at `./examples/example_headshot.png` and it will show here._

![Example Headshot](./examples/example_headshot.png)

---

## ✨ Features

- Builds a full, well-structured headshot prompt from just a few inputs
- Encourages **face preservation** and identity consistency
- Lets you customize suit, shirt, tie, style, and accessories
- Keeps the logo **outside** the subject’s silhouette and clearly visible
- Simple CLI flow so you can run it in a terminal and paste the result into Gemini (or your model of choice)

---

## 🚀 Quickstart

From the project root:

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python headshot_prompt_builder.py
