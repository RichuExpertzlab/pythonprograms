# Dictionary-key value pairs

student = {
    "name": "Anu",
    "age": 20,
    "course": "Python",
    "mark": 85.5,
   
}
student["age"]=21

print(student)

# {'name': 'Anu', 'age': 20, 'course': 'Python', 'mark': 85}

# dict_name={
#     "key":"value"
# }

# Dictionary properties:
# 1.Ordered
# 2.Mutable
# 3.Keys must be unique
# 4.Values can be duplicated
# 5.Different data types
# student = {
#     "name": "Anu",
#     "age": 20,
#     "name": "Ravi"
# }

# print(student)

# student = {
#     "name": "Anu",
#     "course": "Python",
#     "subject": "Python"
# }

# print(student)

student={}
student=dict()


student = {
    "name": "Anu",
    "course": "Python"
  
}
print(student["name"])
print(student["course"])
print(student["mark"])//key error

print(student.get("name"))
print(student.get("course"))
print(student.get("mark"))//none
print(student.get("mark","Not Available"))

print(student.keys())
print(student.values())
print(student.items())

