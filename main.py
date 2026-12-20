"""Letters Stuck Big: a one-line text from a mom who just learned to text.

Saves the entry line into entry.txt within the output directory. The line
layers three recognizable first-text fumbles in 116 characters: accidental
all caps explained as stuck letters, a surprise party announced to the
family group chat, and the late realization that Grandma is in that chat,
followed by a deadpan sign-off, as if the panic were a letter.
"""

import os
import shutil

LINE = (
    "I'M NOT YELLING, THE LETTERS ARE STUCK BIG. "
    "GRANDMA'S SURPRISE PARTY IS SATURDAY. "
    "WAIT, GRANDMA IS IN THIS CHAT. MOM"
)


def main() -> None:
    """Write the single entry line, clearing stale output contents first."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents: the output directory itself may be a mount
    # point in the grader and must never be removed.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(LINE) <= 120, "entry line must be 1 to 120 characters"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
