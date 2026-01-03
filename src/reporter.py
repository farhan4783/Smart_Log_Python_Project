def print_report(summary):
    print("\n📊 LOG ANALYSIS REPORT\n")

    print(f"Total Logs: {summary['total_logs']}")
    print(f"INFO Logs: {summary['info_count']}")
    print(f"WARNING Logs: {summary['warning_count']}")
    print(f"ERROR Logs: {summary['error_count']}")

    print("\n🔥 Top Errors:")
    print(summary["top_errors"])
