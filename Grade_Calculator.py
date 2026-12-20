# Student Marks Calculator
subjects=[]
marks=[]
failed_subjects=0

n=int(input("Enter number of subjects:"))
for i in range(n):
    sub=input("Enter subject " +str(i+1) +" name: ")

    #Keep asking until valid marks are entered (between 1 and 100)
    while True:
        score=float(input("Enter marks for "+sub+"(out of 100): "))
        if score<=0 or score>100:
            print("Invalid marks! Please enter a value between 1 and 100.")
        else:
            break

    subjects.append(sub)
    marks.append(score)


    #Checked if failed in this subject(assuming passing marks=33)
    if score<33:
        failed_subjects=failed_subjects+1


total=sum(marks)
percent=(total/(n*100))*100


# Grade & Final Result Calculation
if failed_subjects>2:
    grade="F (Failed in more than 2 subjects)"
elif percent>=90:
    grade= "A+"
elif percent>=80:
    grade = "A"
elif percent>=70:
    grade = "B"
elif percent>=60:
    grade = "C"
elif percent>=50:
    grade = "D"
else:
    grade = "F"


# Display Result
print("\n------RESULT-----")
for i in range(n):
    print(subjects[i], ":", marks[i])
print("Total Marks:", total, "/", n*100)
print("Percentage:" + str(round(percent,2))+"%")
print("Subjects Failed:", failed_subjects)
print("Grade:", grade)


