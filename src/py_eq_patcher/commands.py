import logging
from pathlib import Path
import tempfile
from . import logcfg # noqa F401
from .helpers import apply_patches, get_zip_and_unpack
from .p99 import get_latest_patch_set
from .exceptions import NoPatchFoundException


logger = logging.getLogger(__name__)


def patch(args):
    """Patches the game directory with the latest patch set

    Parameters
    args: Command line arguments from parse args
    """
    try:
        logger.info("Determining latest patch set")
        latest_patch_set = get_latest_patch_set()

        with tempfile.TemporaryDirectory() as tmpdir:
            extracted_zip_dir = get_zip_and_unpack(
                url=latest_patch_set.url, download_path=tmpdir)
            user_p99_dir = Path(args.folder)
            files_patched = apply_patches(
                extracted_zip_dir, user_p99_dir, dry_run=args.dry_run)
            if files_patched == 0:
                logger.info("No outdated files found in latest patch")
            elif files_patched == 1:
                logger.info("Patched {files_patched} file")
            else:
                logger.info("Patched {files_patched} files")
    except NoPatchFoundException:
        logger.error("Unable to determine latest patch information.")
        exit(1)
    except Exception as e:
        logger.error(f"Unexpected exception: {e}")
