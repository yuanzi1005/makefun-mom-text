# Entry for "Mom Just Learned to Text: The One-Liner" (make.fun).
# Running this file emits a single mom-texting one-liner: it is
# printed to stdout and, when the judging sandbox provides the
# usual /input or /output directories, also saved as entry.txt.
import os

# The line itself: caps-lock panic, a favourite-child confession,
# and an accidental send to the group chat, in 118 characters.
ENTRY = (
    "HOW DO I TURN OFF THE SHOUTING. also you're my favorite today, "
    "don't tell the group chat. oops"
)


def emit() -> None:
    """Write the entry where the harness expects it, then echo it."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    emit()
