# write a code to segregate digits of a number
'''n=int(input("Enter the Number:"))
while n!=0:
    d=n%10
    print(d)
    n//=10'''

#write a code to print sum of digits of a number
'''n=int(input("Enter the number:"))
sum=0
while n!=0:
    d=n%10
    sum+=d
    n//=10
print(sum)'''

'''n=int(input("enter the number:"))
sum=0
i=1
while i<=n:
    sum+=i/(i+1)
    i+=1
print(sum)'''

'''n=int(input("Enter the size:"))
for i in range(n):
    for j in range(n):
        if i==n//2 or j==n//2:
            print("*", end=' ')
        else:
            print(" ", end=" ")
    print()'''

'''n=int(input("Enter the size:"))
for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j==0 or j==n-1 or i+j==0 or i==j:
            print("*", end=' ')
        else:
            print(" ", end=" ")
    print()'''


'''n=int(input("Enter the size:"))
for i in range(n):
    for j in range(n):
        if j==0 or i==n-1 or i==j:
            print("*", end=' ')
        else:
            print(" ", end=" ")
    print()'''
'''n=int(input("Enter the size:"))
for i in range(n):
    for j in range(n):
        if j==n-1 or i==n-1 or i+j==n-1:
            print("*", end=' ')
        else:
            print(" ", end=" ")
    print()'''

'''n=int(input("Enter the size:"))
for i in range(n):
    for j in range(n):
        if i==0 or j==0 or i+j==n-1:
            print("*", end=' ')
        else:
            print(" ", end=" ")
    print()'''

'''n=int(input("Enter the size:"))
for i in range(n):
    for j in range(n):
        if i==0 or j==n-1 or i==j:
            print("*", end=' ')
        else:
            print(" ", end=" ")
    print()'''

'''n=int(input("Enter the number:"))
for i in range(n):
    for j in range(n):
        print("#",end=" ")
    print()'''


# time complexity:O(n) space complexity :O(2)
"""n=int(input("Enter number:"))
for i in range(n):
    print(i,i+100)"""

# 2loops parallely
'''n=int(input("Enter number:"))
for i in range(n):
    print("1")
for i in range(n):
    print("0")'''


'''n=int(input("Enter the number:"))
for i in range(n):
    for j in range(n):
        for k in range(n):
            print(i,j,k,end=' ')
        print()'''
        
'''n=int(input())
while n>2:
    print(n)
    n//=2
print(n)'''

'''n=int(input("enter the number:"))
for i in range(n):
    for j in range(n):
        print("#","$",end=' ')
    print()'''

'''n=5
for i in range(n):
    for j in range(n):
        if i==0 or j==0 or j==4 or i==4 or i==j or i+j==n-1:
            print("#",end=" ")
        else:
            print(" ",end=" ")
    print()'''

'''n=7
for i in range(n):
    for j in range(n):
        if i==0 and j==3 or i==1 and j==2 or i==1 and j==4 or i==2 and j==1 or i==2 and j==2 or i==2 and j==3 or i==2 and j==4 or i==2 and j==5 or i==3 and j==0 or i==3 and j==6:
            print("#",end=" ")
        else:
            print(" ",end=" ")
    print()'''
''''n=5
for i in range(n):
    for j in range(n):
        if j==0 or i==0 or i==8 or i==4:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()'''



'''def sumint(a,b):
    return a+b
n1=int(input("enter the value:"))
n2=int(input("enter the value:"))
result=sumint(n1,n2)
print("sum:",result)'''


'''def sumint(a,b):
    print("sum:", n1+n2)
n1=int(input("enter the value:"))
n2=int(input("enter the value:"))
sumint(n1,n2)'''

'''def sumint():
    n1=int(input("enter the value:"))
    n2=int(input("enter the value:"))
    return n1+n2
print("sum:",sumint())'''

'''def sumint():
    n1=int(input("enter the value:"))
    n2=int(input("enter the value:"))
    print("sum:",n1+n2)
sumint()'''

#Direct recursion
'''def fact(n):
    if n==1:
        return 1
    return n*(n-1)
n=int(input("enter a value:"))
print(fact(n))'''

'''def fact(n):
    if n==1:
        return 1
    return n*fact(n-1)
n=int(input("enter a value:"))
print(fact(n))'''

'''def even(n):
    if n==0:
        return True
    return odd(n-1)
def odd(n):
    if n==0:
        return False
    return even(n-1)
n=int(input("Enter a value"))
print(even(n))'''

'''def num(n):
    if n==0:
        return
    print(n,end='-')
    num(n-1)
n=int(input("Enter the value"))
num(n)'''

'''def num(n):
    if n==100:
        return
    print(n,end='-')
    num(n+1)
n=int(input("Enter the value"))
num(n)'



