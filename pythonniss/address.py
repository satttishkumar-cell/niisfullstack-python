a=10
print(id(a),a)
b=10
print(id(b),a)
print(10)
a=10
print(id(a),a)
a=20
print(id(a),a)

#swapping 2 number 3rd variable
a=10
b=20
print("before swapping=","a=",a,"b=",b)
t=a
a=b
b=t
print("after swapping=","a=",a,"b=",b)

#swapping 2 number without using 3rd variable
a,b,c=10,2.5,"hi"
print(a,b,c)
#second method
a=10
b=20
a,b=b,a 
print(a,b)

#swapping three number left to right with 4th variable
a=10
b=20
c=30
t=a 
a=b
b=c 
c=t 
print(a,b,c)
