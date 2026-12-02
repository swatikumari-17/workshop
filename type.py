name1 = 'swati'     # same output
name2 = "swati"
name3 = '''swati'''

print(name1)
print(name2)
print(name3)

#arthematic operator
a=6
b=2

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b) # find remainder
print(a**b) # find a^b

# relational operator 
a = 20
b = 20
print(a==b) #True
print(a!=b) #False
print(a >= b) #True
print(a > b) #True
print(a <= b) # False
print(a < b) # False

#Assignment operator
num = 10
# num = num + 10 
num+= 10
print("num :",num)

# logical operators
print(not False)
print(not True)

a = 50
b = 30
print(not False)
print(not (a>b))

# in and true answer when both values are true
val1 = True
val2 = True
print("and operator:", val1 and val2)
print("or operator", val1 or val2)
print("or operator", (a == b) or (a>b))


# type conversion
a=2
b=4.56
sum = a+b
print(sum)

# type casting
x = int("2")
y = 4.35

print(type(x))
print(x + y)