from pathlib import Path
import httpx
import pytest
from py_eq_patcher import helpers


def test_get_zip_and_unpack_dls_and_unpacks_with_defaults(mock_zip_transport):
    test_client = httpx.Client(transport=mock_zip_transport)
    test_url = "https://www.foobar.com/files/Foo99FilesV1.zip"
    test_download_path = Path(__file__).parent / "tmp"

    result = helpers.get_zip_and_unpack(
        test_url, test_download_path, client=test_client)

    assert result == test_download_path / "Foo99FilesV1"


def test_get_zip_and_unpack_dls_and_unpacks_with_declared_extract_folder(
        mock_zip_transport):
    test_client = httpx.Client(transport=mock_zip_transport)
    test_url = "https://www.foobar.com/files/Foo99FilesV1.zip"
    test_download_path = Path(__file__).parent / "tmp"

    result = helpers.get_zip_and_unpack(
        test_url,
        test_download_path,
        extract_folder="foobar",
        client=test_client)

    assert result == test_download_path / "foobar"


def test_apply_patches_updates_install_dir_when_updates_available(
        mock_patch_set, mock_install_dir):
    result = helpers.apply_patches(
        patch_dir=mock_patch_set,
        install_dir=mock_install_dir)

    assert result == 1


def test_is_same_file_true(mock_patch_set, mock_install_dir):
    file_a = Path(mock_patch_set) / "file_a.txt"
    file_b = Path(mock_install_dir) / "file_a.txt"
    result = helpers._is_same_file(file_a, file_b)

    assert result == True


def test_is_same_file_false(mock_patch_set, mock_install_dir):
    file_a = Path(mock_patch_set) / "file_a.txt"
    file_b = Path(mock_install_dir) / "file_b.txt"
    result = helpers._is_same_file(file_a, file_b)

    assert result == False
