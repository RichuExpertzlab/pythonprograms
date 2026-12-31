cart=[]
while True:
    print("\n===Shopping Cart====")
    print("1. Add Product")
    print("2. Remove Product")
    print("3. View Cart") 
    print("4. Search Product")
    print("5. Count Products")
    print("6. Sort Products")   
    print("7. Exit")

    choice=int(input("\nEnter your choice")) 
    if choice==1:
        product=input("Enter product name") 
        if product in cart:
            print("Product already exists")
        else:
            cart.append(product)
            print(product ,"Added Successfully")     
    elif choice==2:
        product=input("Enter product to remove")    
        if product in cart:
            cart.remove(product)
            print(product,"Removed Successfully")    
        else:
            print("Product not found")    
    elif choice==3:
        if len(cart)==0:
            print("Your cart is empty") 
        else:
            print("Your Cart:",cart) 
    elif choice==4:
        product=input("Enter product to serach")  
        if product in cart:
            print("Product found")    
        else:
            print("Product not found") 
    elif choice==5:  
        print("Total products",len(cart))    
    elif choice==6:
        cart.sort()
        print("Products sorted successfully") 
        print("Your sorted cart is:",cart)  
    elif choice==7:
        print("Thankyou for shopping")
        break
    else:
        print("Invalid choice!please try again")                     
