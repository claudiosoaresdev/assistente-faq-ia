import os
from pathlib import Path

DOC_EXTENSIONS = frozenset({".md", ".mdx", ".rst", ".txt"})
IGNORED_DIRS = frozenset({".git", "node_modules", ".venv", "venv", "dist", "build", "__pycache__"})
MAX_FILE_BYTES = 1_000_000


def find_doc_files(root: Path) -> list[Path]:
    found: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in IGNORED_DIRS]
        for name in filenames:
            path = Path(dirpath) / name
            if path.suffix.lower() not in DOC_EXTENSIONS:
                continue
            if path.is_symlink() or path.stat().st_size > MAX_FILE_BYTES:
                continue
            found.append(path.relative_to(root))
    return sorted(found)
