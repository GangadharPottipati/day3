# def sum_natural(n):
#     return n * (n + 1) // 2

# # Alternative using loop
# def sum_natural_loop(n):
#     return sum(range(1, n + 1))

# def greet(name):
#     print("hello",name)
# name =input()    
# greet(name)    


# def greet(name,age):
#     print("hello",name,"he is",age,"years")

# name =input() 
# age = int(input())   
# greet(name =name,age = age) 



n = str(input())
s = 0 
power = len(n)
for i in n:
    s+= int(i)**power

if s== int(n):
    print("is amstr")
else:
    print("not amstr")

