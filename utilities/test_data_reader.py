import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

TEST_DATA_PATH = PROJECT_ROOT /"test_data"

def read_json(filename):
    file_path= TEST_DATA_PATH/filename
    with open(file_path,"r",encoding="utf-8") as f:
        data=json.load(f)

    return data

print(PROJECT_ROOT)
