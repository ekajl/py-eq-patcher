import logging
from pathlib import Path
import re
import tempfile
import httpx
from bs4 import BeautifulSoup
from . import logcfg
from .utils import calculate_md5, get_zip_name, get_zip_url, patch_file, save_zip, unzip


logger = logging.getLogger(__name__)

P99_WEBSITE = "https://www.project1999.com/"
P99_WEBSITE_TEXT_RE = "Patch Files"


def patch(args):
    try:
        response = httpx.get(P99_WEBSITE)
        response.raise_for_status()
    except httpx.HTTPError as e:
        logger.error(f"Unexpected error fetching {e.request.url}: {e}")
        exit(1)

    html = response.text
    soup = BeautifulSoup(html, "html.parser")

    patch_link = soup.find('a', text=re.compile(P99_WEBSITE_TEXT_RE))
    if patch_link is None:
        logger.error(f"Did not find a match {P99_WEBSITE_TEXT_RE}, aborting")
        exit(1)

    logger.info(f"Latest patch file set: {patch_link.contents[0]}")

    with tempfile.TemporaryDirectory() as tmpdir:
        zip_name = get_zip_name(patch_link)
        patch_files_save_path = Path(tmpdir) / zip_name
        save_zip(get_zip_url(patch_link), patch_files_save_path)

        extract_dir = zip_name.replace(".zip", "")
        extracted_files_path = Path(tmpdir) / extract_dir
        unzip(patch_files_save_path, extracted_files_path)

        dst_files_path = Path(args.folder)

        patched_file_count = 0
        
        for file_path in extracted_files_path.rglob("*"):
            if file_path.is_file():
                file_match = file_path.relative_to(extracted_files_path)
                dst_file_path = Path(dst_files_path) / file_match
                src_md5 = calculate_md5(file_path)
                dst_md5 = calculate_md5(dst_file_path)
                if dst_md5 is None:
                    logger.debug(
                        f"{file_match} wasn't found in {dst_files_path}, patching..")
                    patch_file(file_path, dst_file_path, args.dry_run)
                    patched_file_count += 1
                elif src_md5 != dst_md5:
                    logger.debug(
                        f"{file_match} updated in latest patch set, patching..")
                    patch_file(file_path, dst_file_path, args.dry_run)
                    patched_file_count += 1
                else:
                    logger.debug(
                        f"{file_match} isn't changed in the lastest patch set, skipping..")
                    continue

        if patched_file_count > 0:
            logger.info(f"Patching complete. {patched_file_count} files updated.")
        else:
            logger.info("Game directory is up to date, no files to patch")
