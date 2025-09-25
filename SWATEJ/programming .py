a = int(input("enter the first number "))
b = int(input("enter the first number "))
c = int(input("enter the third number "))

def largest_of_three (a,b,c):
    if a>= b  and a>= c:
        return a 
    elif  b>=a  and  b>=c :
        return b
    else:
        return c
print(largest_of_three (a,b,c))