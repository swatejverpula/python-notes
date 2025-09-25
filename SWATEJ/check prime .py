num = int (input("enter the number: "))

if num <=1 :
    print(f"{num} is not prime number")
else :
    is_prime = True 
    for i in range(2, num):
        if num % i ==0:
            is_prime = False 
            break
        
    if is_prime:
        print(f"{num} is aprime number.")
    else:
        print(f"{num} is not a prime number")
            