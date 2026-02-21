p=int(input("enter principal amount"))
t=int(input("enter time period"))
r=int(input("enter rate of interest"))
a=p*(1+r/100)**t
ci=a-p
print("compound interest is ",ci)
si=(p*t*r)/100
print("simple interest is",si)