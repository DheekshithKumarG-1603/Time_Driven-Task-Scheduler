from scheduler.extractor import read_excel, read_pdf
from scheduler.validator import validate_input
from scheduler.scheduler import create_schedule

FILE_PATH = r"E:\Task\Data\tasks.xlsx"

if FILE_PATH.endswith(".xlsx"):
    df = read_excel(FILE_PATH)
elif FILE_PATH.endswith(".pdf"):
    df = read_pdf(FILE_PATH)
else:
    raise ValueError("Unsupported file format")

validate_input(df)
schedule = create_schedule(df)

print("\n📅 GENERATED TASK SCHEDULE\n")
for task in schedule:
    print(task)
