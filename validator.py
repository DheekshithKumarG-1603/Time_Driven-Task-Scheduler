def validate_input(df):
    df.columns = df.columns.str.strip().str.lower()

    column_map = {
        "task": "task_name",
        "task name": "task_name",
        "start": "start_time",
        "start time": "start_time",
        "duration": "duration_minutes"
    }
    df.rename(columns=column_map, inplace=True)

    required = {"task_name", "start_time", "duration_minutes"}
    if not required.issubset(df.columns):
        raise ValueError(f"Missing columns. Found: {list(df.columns)}")

    return True
