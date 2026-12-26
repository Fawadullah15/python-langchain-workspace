print("enter your matric marks number")
marks=int(input())
print("enter your FSC marks")
fsc=int(input())
print("enter your mdcat test marks")
mdcat=int(input())
aggregate=(marks*0.10)+(fsc*0.40)+(mdcat*0.50)
print("your aggregate is", aggregate)
if aggregate>= 80:
    print("you are eligible for engineering and medical both")
elif aggregate>=70:
    print("you are eligible for engineering")
