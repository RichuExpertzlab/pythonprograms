students=[]

def calculate_grade(mark):
    if mark>=90:
        return "A Grade"
    elif mark>=80:
        return "B Grade"
    elif mark>=70:
        return "C Grade"
    elif mark>=60:
        return "D Grade"
    else:
        return "Fail" 

for i in range(5):
    print("\nStudent",i+1)
    name=input("Enter student name:")
    while True:
        mark=float(input("Enter marks:"))
        if 0<=mark<=100: 
            break
        else:
            print("Marks must be between 0 and 100")
    students.append({
       "name":name,
       "mark":mark,
       "grade":calculate_grade(mark)
   })         

for student in students:
    print(student["name"])
    print(student["mark"])
    print(student["grade"])
