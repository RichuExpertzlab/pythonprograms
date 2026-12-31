paragraph=input("Enter a paragraph")


paragraph=paragraph.lower()

words=paragraph.split()

words=["apple", "mango", "apple", "orange", "mango", "apple"]
checked=[]

for word in words:
    if word not in checked:
       count=words.count(word)
        
       if count>1:
            print(word,":",count) 
       checked.append(word)       

