import os,csv

csv_file = "std_data.csv"
file_header = [
    "Student_ID",
    "Name",
    "Age",
    "Email",
    "Alternative Email",
    "Password",
    "Confirm password",
    "Course",
    "Fees"
]

if not os.path.exists(csv_file):
    with open(csv_file,"w",newline="",encoding="utf-8") as f:
        write = csv.DictWriter(f,fieldnames=file_header)
        write.writeheader()

# reading the file
def read_csv() -> list[dict]:
    with open(csv_file,"r",encoding="utf-8")as f:
        return list(csv.DictReader(f))


# writing the file
def write_csv(data : list[dict]):
    with open(csv_file,"w",newline="",encoding="utf-8") as f:
        write = csv.DictWriter(f,fieldnames=file_header)
        write.writeheader()
        write.writerows(data)