import argparse


def parse_arguments():

    parsed = argparse.ArgumentParser(
        description="Port warehouse import input folder path"
    )
    parsed.add_argument("--inputpath", required=True, help="input folder path")

    return parsed.parse_args()
