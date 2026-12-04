# Writes the confirmed entry text to /output/entry.txt
import os

ENTRY = """One Pan, One Perfect Omelette (1 serving)
Ingredients: 2 large eggs; 15g butter; 30g grated cheese; 1 tbsp milk; salt and pepper.
1. Beat eggs, milk, salt and pepper 20 seconds until uniform.
2. Melt butter in a non-stick pan on medium-low, 1 min, until foaming.
3. Pour in eggs, stir slowly with a spatula 30 seconds, then let set 30 seconds.
4. Sprinkle cheese, fold in half, cook 30 seconds more. Serve at once."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
