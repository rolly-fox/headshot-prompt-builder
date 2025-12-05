"""
headshot_prompt_builder.py

A reusable tool for generating structured, professional headshot prompts.
This helps produce consistent results when using image-generation models
(Gemini, Banano, Midjourney, etc.).
"""

def build_headshot_prompt(
    name="the subject",
    suit_color="grey",
    shirt_color="white",
    tie_color="blue",
    lighting="soft warm lighting",
    style="James Bond corporate headshot",
    logo="FOX logo in the background, clearly visible",
    accessories="gold American flag lapel pin, subtle tie bar, white pocket square",
    face_preserve=True,
):
    """
    Builds a structured headshot prompt with consistent formatting.
    """

    prompt = []

    # Face preservation
    if face_preserve:
        prompt.append(
            f"Preserve the exact facial features and structure of {name}. "
            "Identity must remain consistent, sharp, and accurate."
        )

    # Core description
    prompt.append(
        f"Professional headshot in {lighting}. "
        f"{style}. "
        f"Subject wearing a {suit_color} suit, {shirt_color} shirt, "
        f"{tie_color} tie. Accessories: {accessories}."
    )

    # Logo background
    prompt.append(
        f"Place the {logo}, positioned fully outside the subject’s silhouette, "
        "clearly visible and not distorted."
    )

    # Camera / quality hints
    prompt.append(
        "Portrait orientation, shallow depth of field, clean background, "
        "high detail, sharp eyes, natural skin texture, realistic lighting."
    )

    return " ".join(prompt)


# ------------------------------------------------------------
# CLI mode (optional)
# ------------------------------------------------------------

def main():
    print("=== Headshot Prompt Builder ===\n")

    name = input("Name of subject (default: 'the subject'): ") or "the subject"
    suit = input("Suit color (default: grey): ") or "grey"
    shirt = input("Shirt color (default: white): ") or "white"
    tie = input("Tie color (default: blue): ") or "blue"
    style = input("Style description (default: James Bond corporate headshot): ") or "James Bond corporate headshot"

    prompt = build_headshot_prompt(
        name=name,
        suit_color=suit,
        shirt_color=shirt,
        tie_color=tie,
        style=style,
    )

    print("\n=== GENERATED PROMPT ===\n")
    print(prompt)
    print("\n========================\n")


if __name__ == "__main__":
    main()
