# # function defenition
# def greet(name):
#     print("hello ",name)
#     # function body
# greet("Richu") 
# #  function call
# greet("Anu")

# def add(a,b,c):
#     print(a+b+c)
# add(2,3,5)    

# def student(name,age,course):
#     print("Name",name)
#     print("Age",age)
#     print("Course",course)

# student("Anu",23,"python")    

# def add(a,b,c):
#     print(a+b+c)
# add(2,3,5) 

# def add(a,b,c):
#     return a+b+c

# result=add(2,3,5) 
# print(result)

# Find the Largest of Three Numbers using function

# def largest_three(a,b,c):
#     # a=34 b=45 c=20
#     if a>=b and a>=c:
#         print ("a is largest")
#     elif b>=c and b>=a:
#          print ("b is largest")
#     else:
#         print ("c is largest")        

# largest_three(34,45,20)

# Count Vowels
def count_vowels(word):
    count = 0
    i = 0
       # education
    while i < 10:
        if word[i] == "a" or word[i] == "e" or word[i] == "i" or word[i] == "o" or word[i] == "u":
            count += 1
        i += 1
    return count


word = input("Enter a word (maximum 10 characters): ")
word1=input("Enter a word (maximum 10 characters): ")
# education
result = count_vowels(word)
print("Number of vowels:", result)

result1 = count_vowels(word1)
print("Number of vowels:", result1)
# def sum(a,b=4):
#     print(a+b)
# sum(5)
# sum(2,3)

# positional

# def sum(a,b,c):
#     print(a+b+c)
# sum(5,3,6)
# sum(2,3)


# def student(name,age):
#     print("Name",name)
#     print("Age",age)

# student("Anu",23)    

# def student(name,age):
#     print("Name",name)
#     print("Age",age)

# student(age=23,name="Anu")    

name="Richu"
def greet():
    name="Anu"
    print("inside",name)
greet()    
greet()
print("outside",name)
