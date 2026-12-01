import json
import csv
import logging

logger = logging.getLogger(__name__)


def extract_tbl(raw):

    suffix = raw.suffix.lower()
    logger.info("file extraction initiated | file=%s", raw.name)

    if suffix == ".json":
        with raw.open("r", newline="", encoding="utf-8") as file:
            table = json.load(file)

        if not isinstance(table, list):
            logger.warning("file received is not valid json | file=%s", raw.name)
            raise ValueError(f"Expected a list of json list from the {raw.name} file")

        return table

    if suffix == ".csv":

        with raw.open("r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))

    raise ValueError(f"Unsupporrted file format {suffix} from the file {raw.name}")
