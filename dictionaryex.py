# student={
#     "name":"Anu",
#     "age":20,
#     "course":"Python",
#     "mark":85
# }
# print(student.keys())
# print(student.values())
# print(student.items())

# marks={
#     "Anu":78,
#     "Ravi":90,
#     "Ammu":45
# }
# print(sum(marks.values()))


# for key,value in student.items():
#     print(key, ":",value)
 
# print(student["name"])   

# print(student["place"])   //KeyError

# print(student.get("name")) 
# print(student.get("place"))  //None

# print(student.get("name","Ammu")) 
# print(student.get("Place","Not Allowed"))

# student={
#     "name":"Anu",
#     "age":20,
#     "course":"Python",
#     "mark":85
# }

# student.update({
#     "Place":"Kochi"
# })

# student.update({
#     "age":23,
#     "mark":90
# })
# print(student)
# student1 = {
#     "name": "Anu",
#     "age": 20
# }

# student2 = {
#     "course": "Python",
#     "mark": 85
# }

# student1.update(student2)

# print(student1)
# setdefault()
# student = {
#     "name": "Anu",
#     "age": 20
# }

# result = student.setdefault("age", 25)

# print(result)
# print(student)

# student = {
#     "name": "Anu",
#     "age": 20
# }

# result = student.setdefault("course", "Python")

# print(result)
# print(student)
# student = {
#     "name": "Anu"
    
# }

# student.setdefault("age")

# print(student)

# update()                        setdefault()

# add new keys                    adds a key if missing
# update existing values          does not update existing values
# can update multiple values      works with one key per call
# return None                     returns the exisiting or inserted value

# student = {
#     "name": "Anu",
#     "age": 20,
#     "course": "Python",
#     "mark": 85
# }

# result = student.pop("age")

# print(result)
# print(student)

# print(student.pop("salary", "Not Available"))
# student = {
#     "name": "Anu",
#     "age": 20,
#     "course": "Python"
# }

# result = student.popitem()

# print(result)
# print(student)

# student.clear()
# print(student)

# student = {
#     "name": "Anu",
#     "age": 20,
#     "course": "Python"
# }

# del student["age"]

# print(student)

# del student

# print(student)
# student1 = {
#     "name": "Anu",
#     "age": 20
# }

# student2 = student1.copy()

# student2["age"] = 25

# print(student1)
# print(student2)

# fromkeys()

# )subjects=["Python","Java","react"]

# result=dict.fromkeys(subjects,0)
# print(result)
# # {'Python':0,'Java':0,'react':0}

# keys=["name","age","course"]
# student=dict.fromkeys(keys)
# print(student

# marks = {
#     "Anu": 85,
#     "Ravi": 90,
#     "Ammu": 75
# }

# # highest=max(marks.values())
# # print(highest)

# for name,mark in marks.items():
#     if mark==max(marks.values()):
#         print(name,mark)

# student = {
#     "name": "Anu",
#     "age": 20
# }

# print("name" in student)
# print("mark" in student)

# print("Anu" in student.values())

# print("mark" not in student)

# print(len(student))
students = {
    "student1": {
        "name": "Anu",
        "age": 20,
        "mark": 85
    },

    "student2": {
        "name": "Ravi",
        "age": 21,
        "mark": 90
    }
}

print(students)
print(students["student1"]["name"])
print(students["student2"]["mark"])

students["student3"]={
    "name":"Ammu",
    "age":22,
    "mark":80
}
print(students)