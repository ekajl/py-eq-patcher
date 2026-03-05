import argparse
from . import commands 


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

    subparsers = parser.add_subparsers()

    add_patch_parser(subparsers)

    args = parser.parse_args()

    if getattr(args, "func", None):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
