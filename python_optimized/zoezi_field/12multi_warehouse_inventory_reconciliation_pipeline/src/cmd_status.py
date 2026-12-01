import argparse


def status_arguments():

    argmt = argparse.ArgumentParser(
        description="Defines the options taken for the reconciliation status]"
    )

    argmt.add_argument(
        "--reconciliation_status",
        choices=[
            "NORMAL",
            "STRICT",
        ],
        required=False,
        default="NORMAL",
        help="the reconciliation status mode to be used for validation",
    )

    return argmt.parse_args()
