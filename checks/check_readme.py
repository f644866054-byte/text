"""Check that the repository homepage identifies the experiment."""
from pathlib import Path


def main():
    readme = Path(__file__).resolve().parents[1] / "README.md"
    if readme.read_text(encoding="utf-8").splitlines()[0] != "# Astra-7D":
        raise SystemExit("Unexpected README title")
    print("Astra-7D README verified")


if __name__ == "__main__":
    main()
