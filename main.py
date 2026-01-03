from src.parser import parse_logs
from src.analyzer import analyze_logs
from src.reporter import print_report

LOG_FILE = "logs/sample.log"

df = parse_logs(LOG_FILE)
summary = analyze_logs(df)
print_report(summary)
