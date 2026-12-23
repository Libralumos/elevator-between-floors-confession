from pathlib import Path

ENTRY = (
    "I stopped between 7 and 8 because the man in 8B has pressed Close Door on 214 people this year, "
    "and today I finally pressed it on him."
)


def main() -> None:
    output_path = Path("/output", "entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
