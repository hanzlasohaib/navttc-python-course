# File Handling, Writing Files in Python, import csv file, insert data of 10 students (his name and id) into csv file.

import csv

with open('students.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['ID', 'Name'])  # Writing header
    writer.writerows([
        [1, 'Alice'],
        [2, 'Bob'],
        [3, 'Charlie'],
        [4, 'David'],
        [5, 'Eva'],
        [6, 'Frank'],
        [7, 'Grace'],
        [8, 'Hannah'],
        [9, 'Ian'],
        [10, 'Jack']
    ])
    
print("Data of 10 students has been written to students.csv")


