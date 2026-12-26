#print the maximum number


print("enter numbers ")
print("a")
a=int(input())
print("b")
b=int(input())
print("c")
c=int(input())
print("d")
d=int(input())

if a>b and a>c and a>d:
    print("A is the largest number which is ",a)
elif b>a and b>c and b>d:
    print("B is the largest number which is ",b)
elif c>a and c>d and c>b:
    print("C is the largest number which is ",c)
elif d>a>b>c:
    print("d is the largest number which is ",d)