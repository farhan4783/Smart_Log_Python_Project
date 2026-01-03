import pandas as pd
from src.utils import LOG_LEVELS

def parse_logs(file_path):
    data = []

    with open(file_path, "r") as file:
        for line in file:
            parts = line.strip().split(" ", 3)
            if len(parts) < 4:
                continue

            date = parts[0]
            time = parts[1]
            level = parts[2]
            message = parts[3]

            if level in LOG_LEVELS:
                data.append([date, time, level, message])

    return pd.DataFrame(data, columns=["date", "time", "level", "message"])
