from http import HTTPStatus
import os
from pathlib import Path
import httpx
import pytest
import zipfile


@pytest.fixture
def p99_mock_page():
    content = """
    <html>
      <head>
        <title>Foo 99</title>
      </head>
      <body>
        <a href="https://www.foobar.com/files/Foo99FilesV1.zip">Foo 99 Patch Files (V1)</a>
      </body>
    </html>
    """
    return content

@pytest.fixture
def mock_p99_page_successful_transport(p99_mock_page):
    return httpx.MockTransport(
        lambda request: httpx.Response(
            HTTPStatus.OK, content=p99_mock_page
        )
    )


@pytest.fixture
def mock_p99_page_no_match_transport():
    content = """
    <html>
      <head><title>foobar</title></head>
    </html>
    """

    return httpx.MockTransport(
        lambda request: httpx.Response(
            HTTPStatus.OK, content=content
        )
    )


@pytest.fixture
def zip_file():
    tmp_path = Path(__file__).parent / "tmp"
    zip_file_path = tmp_path / "mock_patch.zip"

    files_and_content = {
        "file_a.txt": "Test data file_a",
        "file_b.txt": "Test data file_b"
    }

    for f, c in files_and_content.items():
        (tmp_path / f).write_text(c)

    with zipfile.ZipFile(zip_file_path, 'w') as zfile:
        for f in files_and_content.keys():
            zfile.write(tmp_path / f, arcname=f)

    with open(zip_file_path, "rb") as z:
        content = z.read()
        yield content

    for item in tmp_path.rglob("*"):
        if item.name == ".gitkeep":
            continue
        if item.is_file():
            item.unlink()
        else:
            for f in (tmp_path / item.name).rglob("*"):
                f.unlink()
            item.rmdir()

@pytest.fixture
def mock_zip_transport(zip_file):
    return httpx.MockTransport(
        lambda request: httpx.Response(
            HTTPStatus.OK, content=zip_file
        )
    )

@pytest.fixture
def mock_patch_set():
    tmp_path = Path(__file__).parent / "tmp"
    patch_set_path = tmp_path / "mock_patches"

    patch_set_path.mkdir()

    files_and_content = {
        "file_a.txt": "Test data file_a",
        "file_b.txt": "Test data file_b"
    }

    for f, c in files_and_content.items():
        (patch_set_path / f).write_text(c)

    yield patch_set_path

    for item in tmp_path.rglob("*"):
        if item.name == ".gitkeep":
            continue
        if item.is_file():
            item.unlink()
        else:
            for f in (tmp_path / item.name).rglob("*"):
                f.unlink()
            item.rmdir()


@pytest.fixture
def mock_install_dir():
    tmp_path = Path(__file__).parent / "tmp"
    mock_install_path = tmp_path / "mock_install"

    mock_install_path.mkdir()
    
    files_and_content = {
        "file_a.txt": "Test data file_a",
        "file_b.txt": "Test data"
    }

    for f, c in files_and_content.items():
        (mock_install_path / f).write_text(c)

    yield mock_install_path

    for item in tmp_path.rglob("*"):
        if item.name == ".gitkeep":
            continue
        if item.is_file():
            item.unlink()
        else:
            for f in (tmp_path / item.name).rglob("*"):
                f.unlink()
            item.rmdir()

    
    
