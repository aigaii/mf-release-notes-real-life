import os

CHANGELOG_LINE = (
    "v4.2.1 (WONTFIX #308): Reopening the fridge after 11 PM still lowers "
    "culinary standards 15% per cycle instead of spawning new groceries."
)


def emit_release_note() -> None:
    assert 1 <= len(CHANGELOG_LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(CHANGELOG_LINE)


if __name__ == "__main__":
    emit_release_note()
