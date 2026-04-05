#TASK 1
print("---TASK 1---")
raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]
# Variable to store the names of students 103 for the final step
student_103_name = ""

for student in raw_students:
    #1. Clean the data
    clean_name = student["name"].strip().title()
    clean_roll = int(student["roll"])
    clean_marks = [int(mark)for mark in student["marks_str"].split(", ")]

    #2. Validate the name 
    words = clean_name.split()
    is_valid = all(word.isalpha() for word in words)
    validation_status = "valid name" if is_valid else "invalid name"

    # Check if this is roll 103 to save for later
    if clean_roll == 103:
        student_103_name = clean_name
    
    #3. Print the formatted profile card
    print(f"{clean_name} - {validation_status}")
    print("=======================")
    print(f"Student : {clean_name}")
    print(f"Roll No : {clean_roll}")
    print("=======================\n")

# 4. After processing all students, handle roll 103
if student_103_name:
    print("--- Special Output for Roll 103 ---")
    print(student_103_name.upper())
    print(student_103_name.lower())

#TASK 2
print("---TASK 2---")

student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

#Part 1: Subject, Marks, and Grades
print(f"\nReport Card for {student_name}:")
for i in range(len(subjects)):
    sub = subjects[i]
    m = marks[i]

    # Determine grade
    if m >= 90:
        grade = "A+"
    elif m>= 80:
        grade = "A"
    elif m>= 70:
        grade = "B"
    elif m>= 60:
        grade = "C"
    else:
        grade = "F"
    
    print(f"{sub}: {m} ({grade})")

#Calculate and print
total_marks = sum(marks)
average_marks = total_marks / len(marks)

highest_mark = max(marks)
lowest_mark = min(marks)
highest_subject = subjects[marks.index(highest_mark)]
lowest_subject = subjects[marks.index(lowest_mark)]

print("\n--- Performance Summary ---")
print(f"Total Marks: {total_marks}")
print(f"Average Marks: {average_marks:.2f}")
print(f"Highest Score: {highest_subject} ({highest_mark})")
print(f"Lowest Score: {lowest_subject} ({lowest_mark})")

#Marks entry system
print("\n--- Add New Subjects ---")
new_subjects_count = 0

while True:
    new_sub = input("Enter subject name (or type 'done' to stop)").strip()

    #Check if user wants exit
    if new_sub.lower() == 'done':
        break

    mark_input = input(f"Enter marks for {new_sub} (0-100): ").strip()

    #Validation
    
    try: 
        new_mark = int(mark_input) #string to integer
    
        if 0 <= new_mark <= 100:
            subjects.append(new_sub)
            marks.append(new_sub)
            new_subjects_count += 1
            print(f"Added{new_sub} with {new_mark} marks.\n")
        else:
            print("Warning :Marks must be between 0 and 100. Enrtry ignored.\n")
    except ValueError:
        print("Warning :Invalid input. Please enter a valid number. Entry ignored.\n")

#Final output after loop
print("\n--- Final Update ---")
print(f"New subjects added: {new_subjects_count}")

#Calculate updated average 
updated_total = sum(marks)
updated_avg = updated_total / len(marks)
print(f"Updated Average Marks: {updated_avg:.2f}")

#TASK 3
print("--- TASK 3 ---")

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

#Print table header
print(f"{'Name':<17} | {'Average':<7} | {'Status'}")
print("-" * 40)

pass_count = 0
failed_count = 0
topper_name = ""
topper_score = 0.0
total_class_average_sum = 0.0

#Create loop through the data to calculate and print rows
for name, marks in class_data:
    # Calculate the average of current student 
    student_avg = sum(marks) / len(marks)
    total_class_average_sum += student_avg
    
    # Determine Pass/Fail status
    if student_avg >= 60:
        status = "Pass"
        passed_count += 1
    else:
        status = "Fail"
        failed_count += 1
        
    # Check if student is the new highest scorer
    if student_avg > topper_score:
        topper_score = student_avg
        topper_name = name
        
    # Print formatted row
    
    print(f"{name:<18}|  {student_avg:.2f}  | {status}")

# Fnal class average after the loop finishes
class_average = total_class_average_sum / len(class_data)

#Number of students who passed or failed
print("\n--- Class Summary ---")
print(f"Passed: {passed_count}")
print(f"Failed: {failed_count}")
print(f"Class Topper: {topper_name} ({topper_score:.2f})")
print(f"Class Average: {class_average:.2f}")


#TASK4

print("="*40 + "\n")

essay = "python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning."

#Strip whitespace

clean_essay = essay.strip()
print("Step 1: Cleaned Essay")
print(clean_essay)
print("-" * 40)

#convert to titlecase
title_case_essay = clean_essay.title()
print("Step 2: Title Case")
print(title_case_essay)
print("-" * 40)

#occurrences of python
python_count = clean_essay.count("python")
print(f"Step 3: The word 'python' appears {python_count} times.")
print("-" * 40)

#replace with python
replaced_essay = clean_essay.replace("python", "Python 🐍")
print("Step 4: Replaced Text")
print(replaced_essay)
print("-" * 40)

#split into sentences 
sentences_list = clean_essay.split(". ")
print("Step 5: List of Sentences")
print(sentences_list)
print("-" * 40)

#print numbered sentences
print("Step 6: Formatted Numbered Sentences")

for index, sentence in enumerate(sentences_list, 1):

  if not sentence.endswith("."):
    sentence = sentence + "."
        
    print(f"{index}. {sentence}")
    
print("\n")


