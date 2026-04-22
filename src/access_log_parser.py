import json
import os
from enum import Enum


class CardReaderType(Enum):
    OMNIKEY = 1
    ELEVATOR = 2
    SECUREPASS = 3


class AccessLogParser:

    def __init__(self, sites_description_filepath):
        self.sites_description_filepath = sites_description_filepath
        with open(sites_description_filepath) as f:
            sites = json.load(f)
        self._readers = {}
        for b in sites["buildings"]:
            for r in b["cardReaders"]:
                self._readers[r["id"]] = (b["address"], self._classify(r["model"]))

    @staticmethod
    def _classify(model):
        m = model.lower()
        if m.startswith("omnikey"):
            return CardReaderType.OMNIKEY
        if m.startswith("securepass"):
            return CardReaderType.SECUREPASS
        return CardReaderType.ELEVATOR

    def get_log_file_details(self, log_filepath):
        name = os.path.basename(log_filepath)
        for reader_id, (address, kind) in self._readers.items():
            if reader_id in name:
                return (address, reader_id, kind)
        raise ValueError(f"No known reader id found in filename: {name}")
