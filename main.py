"""Empty Mug, 3 PM: One Text, 160 Characters."""

TEXT = (
    "3 PM. You microwaved me empty at 2:47, so now I'm warm, "
    "dry and confused. Coffee fixes two of those."
)


def mug_text() -> str:
    return TEXT


def main() -> None:
    print(mug_text())


if __name__ == "__main__":
    main()
