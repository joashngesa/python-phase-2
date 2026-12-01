import json
from tabulate import tabulate

from src.config import INPUT_DIR
from src.scan import scan_input_dir
from src.cmd_argument import add_cmd_argument
from src.read import extract_tbl
from src.convert import convert_tbl
from src.valid_invalid import validity_tbl_split
from src.transform import transform_tbl
from src.warehouse import group_warehouse_tbl
from src.product import product_category_tbl

arg = add_cmd_argument()

raw = scan_input_dir(INPUT_DIR, arg.file_pattern)
print("File processing commencing..🔎\n")

file_count = 0

for file in raw:

    print(f"📂 {file.name}")
    print(f"\nfile pattern used: {arg.file_pattern}")

    try:

        raw_tbl = extract_tbl(file)
        print(file.name)
        print(tabulate(raw_tbl, headers="keys", tablefmt="grid"))

    except json.JSONDecodeError as error:
        print(f"\n⛔ {file.name} has json errors 🚫")
        print(f"{error}")

        continue

    converted = convert_tbl(raw_tbl)
    print(f"\n📜converted {file.name}")
    print(tabulate(converted, headers="keys", tablefmt="grid"))

    invalid, valid = validity_tbl_split(converted)
    print(f"\n📖 valid  {file.name}")
    print(tabulate(valid, headers="keys", tablefmt="grid"))
    print(f"\n📕 invalid {file.name}")
    print(tabulate(invalid, headers="keys", tablefmt="grid"))

    transformed = transform_tbl(valid)
    print(f"\n📊 transformed {file.name}")
    print(tabulate(transformed, headers="keys", tablefmt="grid"))

    warehouse_synopsis = group_warehouse_tbl(transformed)
    print(f"\n💹🏗️ warehouse_summary {file.name}")
    print(tabulate(warehouse_synopsis, headers="keys", tablefmt="grid"))

    product_synopsis = product_category_tbl(transformed)
    print(f"\n💹📦 product summary {file.name}")
    print(tabulate(product_synopsis, headers="keys", tablefmt="grid"))

    file_count += 1

    print(f"\n✔️ file count total {file_count}")
