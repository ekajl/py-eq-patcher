import hashlib
import logging
import shutil
import httpx


logger = logging.getLogger(__name__)


def get_zip_url(html_match):
    return html_match.attrs.get("href")


def get_zip_name(html_match):
    return get_zip_url(html_match).split("/")[-1]


def save_zip(url, local_path):
    try:
        with httpx.stream("GET", url, timeout=30) as response:
            response.raise_for_status()
            with open(local_path, "wb") as dest:
                for chunk in response.iter_bytes():
                    dest.write(chunk)
        logger.info(f"Saved to {local_path}")
    except httpx.HTTPError as e:
        logger.error(f"Unexpected error fetching {e.request.url}: {e}")
        exit(1)


def unzip(src_zip, dst):
    logger.info(f"Unzipping {src_zip} to {dst}")
    shutil.unpack_archive(src_zip, dst)


def calculate_md5(fname):
    try:
        with open(fname, "rb") as f:
            digest = hashlib.file_digest(f, "md5")
        logger.debug(f"MD5 Digest for {fname}: {digest.hexdigest()}")
        return digest.hexdigest()
    except FileNotFoundError:
        return None
    except IOError as e:
        logger.error(f"Error reading {fname}: {e}")


def patch_file(src, dst, dry_run=False):
    if not dry_run:
        shutil.copy(src, dst)
