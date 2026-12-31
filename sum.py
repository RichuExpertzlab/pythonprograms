# num1 = int(input("Enter a number: "))
# num2 = int(input("Enter another number: "))

# if num1 > num2:
#     print("First number is greater")
# elif num1 < num2:
#     print("Second number is greater")
# else:
#     print("Both numbers are equal")


# mark=int(input("Enter your mark: "))


# if mark>=90:
#     print("Grade: A")
# elif mark>=80:      
#     print("Grade: B")
# elif mark>=70:
#     print("Grade: C")    
# else:
#     print("Grade: D")

age=int(input("Enter your age: ")) 

if age>=18:
    has_license=input("Do you have a driving license? (yes/no): ")
    if has_license=="yes":
        print("You are eligible to drive.")
    else:
        print("You are not eligible to drive without a license.")
else:
    print("You are not eligible to drive as you are under 18.")        

