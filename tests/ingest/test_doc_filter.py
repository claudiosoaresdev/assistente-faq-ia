from pathlib import Path

import pytest

from assistente_faq.ingest.doc_filter import MAX_FILE_BYTES, find_doc_files


def write(root: Path, relative: str, content: str = "conteúdo") -> Path:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


@pytest.mark.parametrize("name", ["README.md", "guia.mdx", "index.rst", "notas.txt", "LEIA.MD"])
def test_should_include_doc_extensions(tmp_path: Path, name: str) -> None:
    # Arrange
    write(tmp_path, name)

    # Act
    result = find_doc_files(tmp_path)

    # Assert
    assert result == [Path(name)]


@pytest.mark.parametrize("name", ["main.py", "app.js", "logo.png", "Makefile"])
def test_should_ignore_non_doc_extensions(tmp_path: Path, name: str) -> None:
    write(tmp_path, name)

    result = find_doc_files(tmp_path)

    assert result == []


@pytest.mark.parametrize("folder", [".git", "node_modules", ".venv", "dist", "build"])
def test_should_skip_ignored_directories(tmp_path: Path, folder: str) -> None:
    write(tmp_path, f"{folder}/README.md")

    result = find_doc_files(tmp_path)

    assert result == []


def test_should_return_paths_relative_to_root(tmp_path: Path) -> None:
    write(tmp_path, "docs/guia/instalacao.md")

    result = find_doc_files(tmp_path)

    assert result == [Path("docs/guia/instalacao.md")]


def test_should_return_sorted_paths(tmp_path: Path) -> None:
    for name in ["z.md", "a.md", "docs/m.md"]:
        write(tmp_path, name)

    result = find_doc_files(tmp_path)

    assert result == [Path("a.md"), Path("docs/m.md"), Path("z.md")]


def test_should_skip_files_larger_than_limit(tmp_path: Path) -> None:
    write(tmp_path, "grande.md", "x" * (MAX_FILE_BYTES + 1))
    write(tmp_path, "pequeno.md")

    result = find_doc_files(tmp_path)

    assert result == [Path("pequeno.md")]


def test_should_skip_symlinks(tmp_path: Path) -> None:
    outside = write(tmp_path / "fora", "segredo.md")
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "link.md").symlink_to(outside)

    result = find_doc_files(repo)

    assert result == []
