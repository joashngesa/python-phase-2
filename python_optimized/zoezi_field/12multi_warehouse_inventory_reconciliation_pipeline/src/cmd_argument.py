import argparse


def add_cmd_argument():

    argmnt = argparse.ArgumentParser(
        description="field pattern for scanning the input directory"
    )
    argmnt.add_argument(
        "--file_pattern", default="inventory*", help="input file pattern"
    )

    return argmnt.parse_args()
