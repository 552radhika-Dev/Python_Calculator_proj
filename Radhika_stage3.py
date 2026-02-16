student_name=input("Enter student name: ")
subj1_mark=int(input("Enter subject1 mark: "))
subj2_mark=int(input("Enter subject2 mark: "))
subj3_mark=int(input("Enter subject3 mark: "))
total_marks = subj1_mark+subj2_mark+subj3_mark
percentage= (total_marks/300)*100
if percentage>=75:
    grade="A"
elif percentage>=60:
    grade="B"
elif percentage>=40:
    grade="C"
elif percentage<40:
    grade="D"
print(f"Total: {total_marks}/300")
print(f"Percentage: {percentage}%")
print(f"Grade: {grade}")



