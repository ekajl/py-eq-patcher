import argparse
import logging
from . import commands, logcfg


logger = logging.getLogger(__name__)


def add_patch_parser(parent):
    parser = parent.add_parser("patch", help="Patch command")
    parser.set_defaults(func=commands.patch)

    parser.add_argument(
        "folder", metavar="[FOLDER]", help="The P99 folder to patch")


def main():
    parser = argparse.ArgumentParser(
        description="Patch your P99 installation with the latest files")
    parser.add_argument(
        "--version",
        "-v",
        action="store_true",
        default=False,
        help="Display version number",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        default=False,
        help="Dry run mode. Does everything short of patching",
    )


    subparsers = parser.add_subparsers()

    add_patch_parser(subparsers)

    args = parser.parse_args()

    if getattr(args, "func", None):
        logger.info("Running patch func")
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
