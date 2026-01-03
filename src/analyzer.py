def analyze_logs(df):
    summary = {}

    summary["total_logs"] = len(df)
    summary["info_count"] = len(df[df["level"] == "INFO"])
    summary["warning_count"] = len(df[df["level"] == "WARNING"])
    summary["error_count"] = len(df[df["level"] == "ERROR"])

    error_messages = df[df["level"] == "ERROR"]["message"]
    summary["top_errors"] = error_messages.value_counts().head(3)

    return summary
