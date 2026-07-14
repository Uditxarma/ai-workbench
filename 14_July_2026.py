print("5"+"6")
print(5+6)
print("5"+str(6))


a=19
b=2

print(a+b)
print(a-b)
print(a*b)
print(a/b)  #always returns float | complete divide quotient

print(a//b)  #floor division | return integer part of the quotient, drop the decimal part
print(a%b)   #modulo division | return the remainder of the division

print(a**b) #a to the power of b




# Attention to (//, %)as they showup in DSA constantly, two patterns are there, one is to find the quotient and the other is to find the remainder.
# Two pattern to remember

#is number is even?
n=10
print(n%2==0)  # True if even, False if odd

#get last digit of a number
n=1234
print(n%10)  #4
print(n//10) #123 | number without last digit removed

#The last pattern ( extract the digit with %10 , shrink the numbrt with //10) is how you can extract digits from a number, and this is how you can reverse a number as well.


#comparison operators
print(5==5)  #True
print(5!=5)  #False
print(5>5)   #False
print(5>=5)  #True
print(5<5)   #False
print(5<=5)  #True

print(5==5.0)  #True | python is dynamically typed language, it will convert the type automatically if possible
print(5==5.0000000000000001)  #True | python is dynamically typed language, it will convert the type automatically if possible
print(5==5.00000000000000001)  #False | python is dynamically typed language, it will convert the type automatically if possible

print(5==5.0000000000000000000000000000000000000000000000000001)  #False | python is dynamically typed language, it will convert the type automatically if possible

print(5!=3)  #True
print(5>3)  #True
print(5>=3)  #True
print(5<3)  #False
print(5<=3)  #False

#  asign a value to a variable | == compares values
x=7
print(x>5 and x<10)  #True -> both are true
print(x<5 or x>6) #True -> atleast one is true
print(not x>5) #False -> flips the result of the expression


# The colonat the end of each condition line is mandatory
# Indenrtation(4 spcaes) is how Python knows what's inside the if - no curly braces like other languages
# Conditions are checkeed in order, and the first one that is true will be executed, and the rest will be skipped


#ternary expression | a one line if/else, very handy for simple conditions
age= 70
status = "adult" if age>=18 else "minor"
print(status)  #adult


#loops
for i in range(5): #0,1,2,3,4
    print(i)

print("-----")
for i in range(1,6): #1,2,3,4,5
    print(i)

print("-----")
for i in range(1,10,2): #1,3,5,7
    print(i)

for i in range(10,0,-1): #10,9,8,7,6,5,4,3,2,1 | looping backwards
    print(i)

print("-----")

for i in range(10,0,-2): #10,8,6,4,2 | looping backwards with step of 2 | Will not work if you use a positive step value, as the start is greater than the stop, or step value is missing.
    print(i)
#range(start, stop, step) | start is inclusive, stop is exclusive, step is the increment/decrement value | to count down you need to use a negative step value | if step is not provided, it defaults to 1 | if start is not provided, it defaults to 0



#Practice
num = int(input("Enter a number: "))
print("Even") if num%2==0 else print("odd")


marks= int(input("emter the marks:"))
if marks>=90:
    print("A")
elif marks>=70:
    print("B")
elif marks>=60:
    print("C")
else:
    print("fail")


sumof= int(input("Enter a number: "))
total=0
for i in range(1,sumof+1):
    total+=i
print(total)


tab=int(input("enter the table number: "))
for i in range(1,11):
    print(f"{tab} x {i} = {tab*i}")


original_digit =int(input("Enter a number: "))
digit = original_digit
print(digit)
reverse_num = 0
while digit> 0:
    rem = (digit%10)
    digit=digit//10
    reverse_num= reverse_num*10 + rem

print(reverse_num)

numm= str(original_digit)
print(numm[::-1])

def max_of_three(a,b,c):
    if a>b and a>c:
        return a
    elif b>a and b>c:
        return b
    else:
        return c

print(max_of_three(90,60,770))


# slicing
s = "hello"
s[1:]     # "ello"   → from index 1 to the end
s[:3]     # "hel"    → from start up to (not including) index 3
s[1:3]    # "el"     → index 1 up to (not including) 3
s[-1]     # "o"      → just the last character (no colon = single index)
s[::-1]   # "olleh"  → the whole string, reversed! (step = -1)