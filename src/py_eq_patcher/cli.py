import argparse
import logging
import sys
import py_eq_patcher
from . import commands, logcfg # noqa F401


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
        action="store_true",
        default=False,
        help="Display version number",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        default=False,
        help="Dry run mode. Does everything short of overwriting files",
    )

    subparsers = parser.add_subparsers()

    add_patch_parser(subparsers)

    args = parser.parse_args()

    if args.version:
        sys.stdout.write(
            f"py-eq-patcher version {py_eq_patcher.__version__}\n")
        sys.exit(0)

    if getattr(args, "func", None):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
