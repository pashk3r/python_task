import json
from abc import ABC, abstractmethod


class FileReader(ABC):
    @abstractmethod
    def read(self, file_path):
        pass


class JsonReader(FileReader):
    def read(self, file_path):
        with open(file_path, mode="r", encoding="utf-8") as file:
            return json.load(file)