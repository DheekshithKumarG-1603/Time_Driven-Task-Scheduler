from datetime import datetime, timedelta, time

def create_schedule(df):
    tasks = []

    for _, row in df.iterrows():
        start_val = row["start_time"]

        if isinstance(start_val, time):
            start_dt = datetime.combine(datetime.today(), start_val)
        else:
            start_dt = datetime.strptime(str(start_val), "%H:%M")

        end_dt = start_dt + timedelta(minutes=int(row["duration_minutes"]))

        tasks.append({
            "task": row["task_name"],
            "start_dt": start_dt,
            "end_dt": end_dt
        })

    # SORT BY START TIME
    tasks.sort(key=lambda x: x["start_dt"])

    schedule = []
    for idx, t in enumerate(tasks, start=1):
        schedule.append({
            "Task": t["task"],
            "Priority": idx,
            "Start Time": t["start_dt"].strftime("%H:%M"),
            "End Time": t["end_dt"].strftime("%H:%M")
        })

    return schedule
