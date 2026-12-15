# # Create and Write to a File ("w")

# with open("students_data.txt", "w") as file:
#     file.write("hello world!\n")
#     file.write("This is my first file in python\n")
# print("File created and saved successfuly")    

# # Read the File ("r")

# with open("students_data.txt" , "r") as file:
#     for line in file:
#         print("line:", line.strip())


# # Append (Add) More Text ("a")

# with open("students_data.txt","a") as file:
#     file.write("This line add later!")

# print("new line is add")

# -----------------------------------------------------------------
# ---------------------------CSV file----------------------------
# -------------------------------------------------------------------

with open("students_data.csv" , "w") as file:
    file.write("Student ID,Name,Age,Email,Alternative Email,Password,Confirm password,Course,Fees\n")
    file.write("c8d76e42-7a54-4a7b-a2c1-8488e0b6b553,Rahul Sharma,21,rahul.sharma@university.edu,rahul.personal@gmail.com,Secure@123,Secure@123,Data Science,95000\n")
    file.write("a41f6e91-3b71-4965-b1a9-39fdf01bc49a,Priya Patel,19,priya.patel@university.edu,priya.personal@gmail.com,Code#2024,Code#2024,Cybersecurity,90000\n")
    file.write("2ef72dc8-6391-4e4b-911b-ec051c50402b,John Smith,23,john.smith@university.edu,john.personal@gmail.com,Student$99,Student$99,Computer Science,85000\n")
    file.write("e198b958-8b54-49c5-84dc-66ce99a6bb45,Sneha Rao,20,sneha.rao@university.edu,sneha.personal@gmail.com,Priya!Pass,Priya!Pass,Artificial Intelligence,110000\n")
    file.write("0e6538c6-76a0-4354-9a03-7cb6256c7cb0,David Miller,22,david.miller@university.edu,david.personal@gmail.com,David*789,David*789,Web Development,60000")

print("students_data.csv is created")

# Reading the csv file

# with open("students_data.csv","r") as file:
#     for line in file:
#         data = line.strip().split(",")
#         print(data)
