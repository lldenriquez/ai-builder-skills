"""Prepare the static landing page's download assets; no third-party dependencies."""
from pathlib import Path
from shutil import copyfile
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
DOWNLOADS = ROOT / "docs" / "downloads"
SKILL_NAMES = ("recap", "in-your-own-words", "scope", "challenge", "verify")
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
DOWNLOADS.mkdir(parents=True, exist_ok=True)

for name in SKILL_NAMES:
    source = ROOT / "skills" / name / "SKILL.md"
    with ZipFile(DOWNLOADS / f"{name}.zip", "w", ZIP_DEFLATED) as archive:
        archive.write(source, f"{name}/SKILL.md")
        archive.write(ROOT / "LICENSE", f"{name}/LICENSE")
        archive.write(ROOT / "CREDITS.md", f"{name}/CREDITS.md")

for source, name in [
    (ROOT / "PROMPTS.md", "PROMPTS.md"),
    (ROOT / "CREDITS.md", "CREDITS.md"),
    (ROOT / "LICENSE", "LICENSE.txt"),
]:
    copyfile(source, DOWNLOADS / name)

full = DOWNLOADS / f"ai-builder-skills-v{VERSION}.zip"
with ZipFile(full, "w", ZIP_DEFLATED) as archive:
    for name in ["README.md", "INSTALL.md", "PROMPTS.md", "LICENSE", "CREDITS.md", "VERSION"]:
        archive.write(ROOT / name, name)
    for folder in ["skills", "tests"]:
        for source in sorted((ROOT / folder).rglob("*")):
            if source.is_file():
                archive.write(source, source.relative_to(ROOT).as_posix())

for name in SKILL_NAMES:
    with ZipFile(DOWNLOADS / f"{name}.zip") as archive:
        assert archive.testzip() is None
        assert archive.read(f"{name}/SKILL.md") == (ROOT / "skills" / name / "SKILL.md").read_bytes()
with ZipFile(full) as archive:
    assert archive.testzip() is None
    for name in SKILL_NAMES:
        assert archive.read(f"skills/{name}/SKILL.md") == (ROOT / "skills" / name / "SKILL.md").read_bytes()
print(f"Built and validated {len(SKILL_NAMES) + 1} ZIP downloads for v{VERSION}.")
