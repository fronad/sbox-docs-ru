from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
README = ROOT / "README.md"

START = "<!-- TRANSLATION-PROGRESS:START -->"
END = "<!-- TRANSLATION-PROGRESS:END -->"

WIDTH = 20

def main():
    if not DOCS.exists():
        raise SystemExit("docs directory not found")

    complete = 0
    partial = 0
    total = 0

    for file in DOCS.rglob("*.md"):
        if not file.is_file():
            continue

        total += 1

        content = file.read_text(encoding="utf-8-sig")

        match = re.search(
            r"<!--\s*translation-status:\s*(complete|partial)\s*-->",
            content,
            re.IGNORECASE
        )

        if not match:
            continue

        status = match.group(1).lower()

        if status == "complete":
            complete += 1
        elif status == "partial":
            partial += 1

    if total == 0:
        raise SystemExit("No Markdown files found")

    untranslated = total - complete - partial

    progress = (complete + partial * 0.5) / total * 100

    filled = round(progress / 100 * WIDTH)

    bar = "█" * filled + "░" * (WIDTH - filled)

    result = [
        START,
        f"**Прогресс перевода: {progress:.1f}%**",
        "",
        f"`{bar}`",
        "",
        f"Полностью: {complete} · "
        f"В процессе: {partial} · "
        f"Не начато: {untranslated} · "
        f"Всего: {total} страниц.",
        "",
        "*Расчёт: полная страница = 1, частичная = 0,5.*",
        END
    ]

    readme = README.read_text(encoding="utf-8-sig")

    if START not in readme or END not in readme:
        raise SystemExit("Progress markers not found in README.md")

    before, remainder = readme.split(START, 1)
    _, after = remainder.split(END, 1)

    updated = before + "\n".join(result) + after

    README.write_text(updated, encoding="utf-8")

    print(f"Translation progress: {progress:.1f}%")
    print(f"Complete: {complete}")
    print(f"Partial: {partial}")
    print(f"Untranslated: {untranslated}")
    print(f"Total: {total}")


if __name__ == "__main__":
    main()