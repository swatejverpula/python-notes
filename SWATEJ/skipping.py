"""for number in range (1,6):
    if number == 3:
        print("skipping 3",)"""
        
#skip negative numbers
"""list1 = [1, -2, 3, -4, 5]
for num in list1:
    if num<0:
        continue
    print(num)"""
    
    
#skip multiples
"""list = [-5, 6, 8, 9, -10]
for num in list:
    if num%3:
        continue
    print(num)"""
    
    
#skip multiples of 3
for i in range (1,11):
    if i % 3 == 0:
        continue
    print(i)
        