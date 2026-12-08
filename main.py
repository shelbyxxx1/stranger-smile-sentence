import os
from pathlib import Path


SENTENCE = (
    "If a toddler offers you an imaginary cookie, accept it with both hands; "
    "the chef can't reach the counter yet, but the hospitality is impeccable."
)

def main() -> None:
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_directory.mkdir(parents=True, exist_ok=True)
    (output_directory / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
