import csv
from pathlib import Path


def write_output(data, output_path, output_delimiter, output_columns):

    data_path = Path(output_path)
    data_path.parent.mkdir(parents=True, exist_ok=True)

    with data_path.open("w", encoding="utf-8", newline="") as file:
        write = csv.DictWriter(
            file,
            fieldnames=output_columns,
            delimiter=output_delimiter,
            extrasaction="ignore",
        )
        write.writeheader()
        write.writerows(data)
