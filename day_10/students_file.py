import os , csv
from typing import List

# class students_file:
CSV_file = "students_data.csv"
File_header = [
    "Student ID",
    "Name",
    "Age",
    "Email",
    "Alternative Email",
    "Password",
    "Confirm password",
    "Course",
    "Fees",
    ]

if not os.path.exists(CSV_file):
    with open(CSV_file,"w",newline="",encoding="utf-8") as f:
        write = csv.DictWriter(f,fieldnames=File_header)
        write.writeheader()

# reading the file
def read_csv() -> list[dict]:
    with open(CSV_file,"r",encoding="utf-8")as f:
        return list(csv.DictReader(f))


# writing the file
def write_csv(data : list[dict]):
    with open(CSV_file,"w",newline="",encoding="utf-8") as f:
        write = csv.DictWriter(f,fieldnames=File_header)
        write.writeheader()
        write.writerows(data)


# # =============== TEST CODE ===============
# if __name__ == "__main__":
#     # print("Test 1: Reading empty file...")
#     # print(read_csv())  # Should print [] because only header exists

#     sample_students = [
#         {
#             "Student ID": "1111",
#             "Name": "Rahul Sharma",
#             "Age": 21,
#             "Email": "rahul@edu.com",
#             "Alternative Email": "rahul@gmail.com",
#             "Password": "Secure@123",
#             "Course": "Data Science",
#             "Fees": 95000,
#         },
#         {
#             "Student ID": "2222",
#             "Name": "Priya Patel",
#             "Age": 19,
#             "Email": "priya@edu.com",
#             "Alternative Email": "priya@gmail.com",
#             "Password": "Code#2024",
#             "Course": "Cybersecurity",
#             "Fees": 90000,
#         },
#     ]

#     # print("\nTest 2: Writing sample data...")
#     # write_csv(sample_students)
#     # print("Data written successfully!")

#     print("\nTest 3: Reading data back...")
#     all_students = read_csv()
#     print(f"Total students imported: {len(all_students)}\n")

#     for student in all_students:
#         print(student)

