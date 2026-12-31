
# for i in range(1,4):
#     for j in range(1,4):
#         print(j,end=" ")
#     print()    

# for i in range(1,6):
#     if(i==3):
#         continue
#     print(i)


correct_pwd="python123"
attempts=1

while attempts<=3:
    password=input("Enter password") 
    if password==correct_pwd:
        print("Login successful")
        break
    else:
        print("wrong password") 
    attempts+=1;    

for i in range(1, 4):
    for j in range(1, 4):
       pass
    print(j)