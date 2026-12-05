import sys
import os
from collections import defaultdict

EXTENSIONS = {
    ".py": "Python 3",
    ".py2": "Python 2",
    ".py1": "Python 1",
    ".opy": "Python 0.9",
    ".cpp": "C++",
    ".cc": "C++",
    ".cxx": "C++",
    ".c": "C",
    ".h": "C",
    ".hpp": "C++",
    ".cs": "C#",
    ".java": "Java",
    ".kt": "Kotlin",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".html": "HTML",
    ".css": "CSS",
    ".php": "PHP",
    ".rb": "Ruby",
    ".go": "Go",
    ".rs": "Rust",
    ".swift": "Swift",
    ".sh": "Shell",
    ".bat": "Batch",
    ".lnasm64": "X86_64 Linux NASM Assembly",
    ".wnasm64": "X86_64 Windows NASM Assembly",
    ".tasmdos": "TASM DOS Assembly",
    ".nasmfree": "FreeBSD NASM Assembly",
    ".sql": "SQL",
    ".lua": "Lua",
    ".pl": "Perl",
    ".r": "R",
    ".dart": "Dart",
    ".xml": "XML",
    ".json": "JSON",
    ".srcc": "SRCC",
    ".bfppp": "Brainfuck+++",
    ".bfpp": "Brainfuck++",
    ".mimic": "The Mimic",
    ".bf": "Brainfuck",
    ".pyowo": "PythOwO",
    ".pyowopp": "PythOwO++",
    ".tbin": "Bynary",
    ".zsh": "Z Shell",
    ".zs": "ZSharp",
    ".zombie": "Zombie",
    ".zsq": "Zsq",
    ".zscr": "ZScript",
    ".cmm": "C--",
    ".ci": "Ć",
    ".cst": "C∗",
    ".clvm": "Charcoal verbose mode",
    ".cl": "Charcoal",
    ".ch": "Charly",
    ".chas": "ChaScript",
    ".cbot": "Cbot",
    ".chs": "ChaveScript",
    ".cheese": "Cheese++",
    ".chipy": "Chinese Python",
    ".come": "Come Here",
    ".cool": "Cool",
    ".cson": "CSON",
    ".hc": "HolyC",
    ".ddos": "DOS DEBUG Scripting Language",
    ".bcpp31": "Borland C++ 3.1",
    ".bhpp31": "Borland C++ 3.1",
    ".pyowosh": "PythOwO#",
    ".pym": "PyCreate",
    ".cmd": "Windows Command Line",
    ".sdd": "Source's Data Language",
    ".mcfunction": "MC Function",
    ".mak": "Makefile",
    ".asm": "Assembly",
    ".v": "Verilog",
    ".txt": "Text",
    ".md": "Markdown"
}

def count_lines(directory):
    totals = defaultdict(int)

    for root, dirs, files in os.walk(directory):
        # Ignore common generated/dependency directories
        dirs[:] = [
            d for d in dirs
            if d not in {
                ".git", "__pycache__", "node_modules",
                "venv", ".venv", "build", "dist"
            }
        ]

        for filename in files:
            if filename == "makefile" or filename == "Makefile":
                try:
                    filepath = os.path.join(root, filename)
                    with open(filepath, "r", encoding="utf-8") as file:
                        lines = sum(1 for _ in file)

                    language = "Makefile"
                    totals[language] += lines

                except (UnicodeDecodeError, OSError):
                    print(f"Skipped: {filepath}")
            elif filename == "CMakeLists.txt":
                try:
                    filepath = os.path.join(root, filename)
                    with open(filepath, "r", encoding="utf-8") as file:
                        lines = sum(1 for _ in file)

                    language = "CMake"
                    totals[language] += lines

                except (UnicodeDecodeError, OSError):
                    print(f"Skipped: {filepath}")
            elif filename == "requirements.txt":
                try:
                    filepath = os.path.join(root, filename)
                    with open(filepath, "r", encoding="utf-8") as file:
                        lines = sum(1 for _ in file)

                    language = "Pip Requirements"
                    totals[language] += lines

                except (UnicodeDecodeError, OSError):
                    print(f"Skipped: {filepath}")
            elif filename == ".gitattributes":
                try:
                    filepath = os.path.join(root, filename)
                    with open(filepath, "r", encoding="utf-8") as file:
                        lines = sum(1 for _ in file)

                    language = "Git Properties"
                    totals[language] += lines

                except (UnicodeDecodeError, OSError):
                    print(f"Skipped: {filepath}")
            elif filename == ".gitignore":
                try:
                    filepath = os.path.join(root, filename)
                    with open(filepath, "r", encoding="utf-8") as file:
                        lines = sum(1 for _ in file)

                    language = "Git Ignore"
                    totals[language] += lines

                except (UnicodeDecodeError, OSError):
                    print(f"Skipped: {filepath}")
            elif filename.lower() == "license" or filename.lower() == "copying" or \
                 filename.lower() == "license.txt" or filename.lower() == "copying.txt" or\
                 filename.lower() == "license.md" or filename.lower() == "copying.md":
                try:
                    filepath = os.path.join(root, filename)
                    with open(filepath, "r", encoding="utf-8") as file:
                        lines = sum(1 for _ in file)

                    language = "License"
                    totals[language] += lines

                except (UnicodeDecodeError, OSError):
                    print(f"Skipped: {filepath}")
            else:
                extension = os.path.splitext(filename)[1].lower()
                if extension not in EXTENSIONS:
                    continue

                filepath = os.path.join(root, filename)

                try:
                    with open(filepath, "r", encoding="utf-8") as file:
                        lines = sum(1 for _ in file)

                    language = EXTENSIONS[extension]
                    totals[language] += lines

                except (UnicodeDecodeError, OSError):
                    print(f"Skipped: {filepath}")

    return totals


def main():
    directory = sys.argv[1] if len(sys.argv) > 1 else "."

    if not os.path.isdir(directory):
        print("Invalid directory!")
        return

    results = count_lines(directory)

    print("\n========== CODE STATISTICS ==========\n")

    total = sum(results.values())

    for language, lines in sorted(
        results.items(),
        key=lambda item: item[1],
        reverse=True
    ):
        percentage = (lines / total * 100) if total else 0

        print(
            f"{language:<20} "
            f"{lines:>10,} lines "
            f"({percentage:>5.1f}%)"
        )

    print("-" * 48)
    print(f"{'TOTAL':<20} {total:>10,} lines")
    print(f"\nLanguages detected: {len(results)}")


if __name__ == "__main__":
    main()

