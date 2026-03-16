import hashlib
import logging
from pathlib import Path
import re
import shutil
import httpx
from bs4 import BeautifulSoup
from .exceptions import NoPatchFoundException


logger = logging.getLogger(__name__)


def get_zip_and_unpack(
        url, download_path, extract_folder=None, client=httpx.Client()):
    """Downloads the zip file at the url and extracts it to specified path and folder

    Parameters:
    url (str): The zip url
    download_path (Path): The path to download the zip to
    extract_folder (Path, optional): The folder to unzip to, relative to the download path. Defaults to the name of the zip
    client (httpx.Client, optional): The httpx client to use for requests

    Returns:
    Path: The location the zip is extracted to
    """
    zip_name = url.split('/')[-1]
    zip_download_location = Path(download_path) / zip_name
    _save_zip(url, zip_download_location, client)

    if extract_folder is None:
        extract_folder = zip_name.replace(".zip", "")

    zip_extract_location = Path(download_path) / extract_folder
    _unzip(zip_download_location, zip_extract_location)

    return zip_extract_location


def _save_zip(url, local_path, client):
    """Downloads a file from the url and saves it to a local path

    Parameters:
    url (str): The url of the file
    local_path (Path): The destination to save the file to
    client (httpx.Client): The httpx client to use for requests
    """
    with client.stream("GET", url, timeout=30) as response:
        response.raise_for_status()
        with open(local_path, "wb") as dest:
            for chunk in response.iter_bytes():
                dest.write(chunk)


def _unzip(src_zip, dst):
    """A tiny wrapper over shutil unpack_archive, named for convenience

    Parameters:
    src_zip (Path): The path to the zip / archive
    dst (Path): The path to extract to
    """
    logger.debug(f"Unzipping {src_zip} to {dst}")
    shutil.unpack_archive(src_zip, dst)


def apply_patches(patch_dir, install_dir, dry_run=False):
    """Copy files from the patch directory to the install directory if they've been updated

    Parameters:
    patch_dir (Path): The path to the patch files
    install_dir (str): The user's game installation directory
    dry_run (bool, Optional): Apply patches in dry run mode

    Returns:
    int: The number of patches files
    """
    patched_file_count = 0

    for item in patch_dir.rglob("*"):
        if item.is_file():
            file_path = item.relative_to(patch_dir)
            install_file_path = Path(install_dir) / file_path
            if _is_same_file(item, install_file_path) is False:
                if dry_run is False:
                    shutil.copy(item, install_file_path)
                patched_file_count += 1

    return patched_file_count


def _is_same_file(a, b):
    """Checks if two files are the same by comparing MD5 sums

    Parameters:
    a (Path): Path to the first file
    b (Path): Path to the second file

    Returns:
    bool: True if they are the same, False otherwise
    """
    file_a_checksum = _calculate_md5(a)
    file_b_checksum = _calculate_md5(b)

    if file_b_checksum is None or file_b_checksum != file_a_checksum:
        return False

    return True


def _calculate_md5(fname):
    try:
        with open(fname, "rb") as f:
            digest = hashlib.file_digest(f, "md5")
        logger.debug(f"MD5 Digest for {fname}: {digest.hexdigest()}")
        return digest.hexdigest()
    except FileNotFoundError:
        return None


def patch_file(src, dst, dry_run=False):
    if not dry_run:
        shutil.copy(src, dst)
