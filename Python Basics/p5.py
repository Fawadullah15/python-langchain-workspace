print("Enter student name")
name = input()
print("enter your marks in 5 subjects")
marks = []
for i in range(5):
    mark = int(input())
    marks.append(mark)
total = sum(marks)
percentage = (total / 500) * 100
print("Total marks:", total)
print("Percentage:", percentage)
if percentage >= 90:
    grade = 'A'
elif percentage >= 80:
    grade = 'B'
elif percentage >= 70:
    grade = 'C'
elif percentage >= 60:
    grade = 'D'
else:
    grade = 'F'
print("Grade:", grade)  
print("Student Name:", name)
print("Thank you!")
    

