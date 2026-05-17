import json
import os

FILE_PATH = "data/queue.json"

class FileHandler:
    @staticmethod
    def load():
        if not os.path.exists(FILE_PATH):
            return []
        with open(FILE_PATH, "r") as f:
            return json.load(f)

    @staticmethod
    def save(data):
        os.makedirs("data", exist_ok=True)
        with open(FILE_PATH, "w") as f:
            json.dump(data, f, indent=4)