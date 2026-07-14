# print("5"+"6")
# print(5+6)
# print("5"+str(6))


# a=19
# b=2

# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)  #always returns float | complete divide quotient

# print(a//b)  #floor division | return integer part of the quotient, drop the decimal part
# print(a%b)   #modulo division | return the remainder of the division

# print(a**b) #a to the power of b




# # Attention to (//, %)as they showup in DSA constantly, two patterns are there, one is to find the quotient and the other is to find the remainder.
# # Two pattern to remember

# #is number is even?
# n=10
# print(n%2==0)  # True if even, False if odd

# #get last digit of a number
# n=1234
# print(n%10)  #4
# print(n//10) #123 | number without last digit removed

# #The last pattern ( extract the digit with %10 , shrink the numbrt with //10) is how you can extract digits from a number, and this is how you can reverse a number as well.


# #comparison operators
# print(5==5)  #True
# print(5!=5)  #False
# print(5>5)   #False
# print(5>=5)  #True
# print(5<5)   #False
# print(5<=5)  #True

# print(5==5.0)  #True | python is dynamically typed language, it will convert the type automatically if possible
# print(5==5.0000000000000001)  #True | python is dynamically typed language, it will convert the type automatically if possible
# print(5==5.00000000000000001)  #False | python is dynamically typed language, it will convert the type automatically if possible

# print(5==5.0000000000000000000000000000000000000000000000000001)  #False | python is dynamically typed language, it will convert the type automatically if possible

# print(5!=3)  #True
# print(5>3)  #True
# print(5>=3)  #True
# print(5<3)  #False
# print(5<=3)  #False

# #  asign a value to a variable | == compares values
# x=7
# print(x>5 and x<10)  #True -> both are true
# print(x<5 or x>6) #True -> atleast one is true
# print(not x>5) #False -> flips the result of the expression


# # The colonat the end of each condition line is mandatory
# # Indenrtation(4 spcaes) is how Python knows what's inside the if - no curly braces like other languages
# # Conditions are checkeed in order, and the first one that is true will be executed, and the rest will be skipped


# #ternary expression | a one line if/else, very handy for simple conditions
# age= 70
# status = "adult" if age>=18 else "minor"
# print(status)  #adult


# #loops
# for i in range(5): #0,1,2,3,4
#     print(i)

# print("-----")
# for i in range(1,6): #1,2,3,4,5
#     print(i)

# print("-----")
# for i in range(1,10,2): #1,3,5,7
#     print(i)

# for i in range(10,0,-1): #10,9,8,7,6,5,4,3,2,1 | looping backwards
#     print(i)

# print("-----")

# for i in range(10,0,-2): #10,8,6,4,2 | looping backwards with step of 2 | Will not work if you use a positive step value, as the start is greater than the stop, or step value is missing.
#     print(i)
# #range(start, stop, step) | start is inclusive, stop is exclusive, step is the increment/decrement value | to count down you need to use a negative step value | if step is not provided, it defaults to 1 | if start is not provided, it defaults to 0



# #Practice
# num = int(input("Enter a number: "))
# print("Even") if num%2==0 else print("odd")


# marks= int(input("emter the marks:"))
# if marks>=90:
#     print("A")
# elif marks>=70:
#     print("B")
# elif marks>=60:
#     print("C")
# else:
#     print("fail")


# sumof= int(input("Enter a number: "))
# total=0
# for i in range(1,sumof+1):
#     total+=i
# print(total)


# tab=int(input("enter the table number: "))
# for i in range(1,11):
#     print(f"{tab} x {i} = {tab*i}")


# original_digit =int(input("Enter a number: "))
# digit = original_digit
# print(digit)
# reverse_num = 0
# while digit> 0:
#     rem = (digit%10)
#     digit=digit//10
#     reverse_num= reverse_num*10 + rem

# print(reverse_num)

# numm= str(original_digit)
# print(numm[::-1])

# def max_of_three(a,b,c):
#     if a>b and a>c:
#         return a
#     elif b>a and b>c:
#         return b
#     else:
#         return c

# print(max_of_three(90,60,770))


# # slicing
# s = "hello"
# s[1:]     # "ello"   → from index 1 to the end
# s[:3]     # "hel"    → from start up to (not including) index 3
# s[1:3]    # "el"     → index 1 up to (not including) 3
# s[-1]     # "o"      → just the last character (no colon = single index)
# s[::-1]   # "olleh"  → the whole string, reversed! (step = -1)


# # A string is sequence of characters. two things define how you work with strings in python: indexing/slicing and immutability

# #slicing
# s = "python"
# print(s[1:4])   # "yth"
# print(s[:3])    # "pyt"
# print(s[3:])    # "hon"
# print(s[::-1])  # "nohtyp"   → reversed string, very commonly used
# print(s[::2])   # "pto"      → every 2nd character


# #string is immutability --string cannot be changed in place, if you want to modify a string, you must build a new string:

# # s = "python"
# # s[0] = "P"    # ERROR! TypeError: 'str' object does not support item assignment


# s = "python"
# s = "P" + s[1:]     # "Python"  → new string, old one discarded

# #This matters a lot in DSA — algorithms that "build a string char by char" usually build a list of characters first (since lists are mutable), then join it into a string at the end. You'll see this pattern below.

# s = "  Hello World  "

# s.strip()          # "Hello World"        → removes leading/trailing whitespace
# s.lower()          # "hello world"
# s.upper()          # "HELLO WORLD"
# s.split()          # ["Hello", "World"]   → splits by whitespace into a LIST
# s.split("o")       # ["Hell", " W", "rld"] → splits by any character you choose
# "-".join(["a","b","c"])   # "a-b-c"       → opposite of split: list → string

# s.isdigit()        # False  → True only if ALL characters are digits
# s.isalpha()        # False  → True only if ALL characters are letters
# s.count("l")       # counts occurrences of a substring
# s.replace("o", "0") # replaces all occurrences
# print(s.strip().title())


# # ord() and chr() — convert between a character and its ASCII number. Used constantly for problems like "count letter frequency" or "check anagram":
# print(ord('a'))    # 97
# print(ord('b'))    # 98
# print(chr(97))      # 'a'

# # Trick: get position of a letter in the alphabet (a=0, b=1, ...)
# print(ord('c') - ord('a'))   # 2

# # The string ↔ list conversion pattern (important, because strings are immutable but lists aren't):

# s = "hello"
# char_list = list(s)          # ['h', 'e', 'l', 'l', 'o']
# char_list[0] = 'H'            # this works! lists ARE mutable
# new_s = "".join(char_list)    # "Hello"  → convert back to string


# abc=" Hello India number one"
# print(abc.split())
# print(list(abc.strip()))

# #Lists: A list is an ordered, mutable(changeable) collection
# nums = [10, 20, 30, 40, 50]

# #indexing and silicing- works exactly like strings 
# print(nums[1:4]) # [20,30,40]

# #since list is mutable we can change element directly
# nums[2]=22
# print(nums)

# #common operators
# nums.append(23)     # [10, 20, 30, 40]        → add to end
# print(nums)

# nums.insert(1, 99)  # [10, 99, 20, 22, 40, 50, 23]     → insert at index 1
# print(nums)

# nums.pop()          # remove last element | If no index is provided, the last element is removed
# print(nums)

# print(nums.pop(0))  # remove & returns element at index 0 (10) | remove the index value

# nums.remove(20)     # removes only the first occurrence of x. | remove the value
# print(nums)

# """Only the first 20 is removed.
# If you want to remove all occurrences of 20
# Use a list comprehension:"""

# nums = [10, 20, 30, 20, 40]

# nums = [x for x in nums if x != 20]
# print(nums)

# nums.sort()         #sort in ascending order
# print(nums)

# nums.reverse()      #reverse the list
# print(nums)

# nums.count(22)      #count the number of occurrences of an element
# print(nums)

# nums.index(22)      #return the index of the first occurrence of an element
# print(nums)

# nums.copy()         # returns a copy of the list
# print(nums)

# len(nums)           # number of elements
# 30 in nums          # True/False → is 30 present? (checks by value)


# #Sorting:
# numms = [5,2,4,6]
# numms.sort()    # sorts IN PLACE, modifies nums directly, returns None
# print(numms)   # [2,4,5,6] 

# numms.sort(reverse=True)
# print(numms)

# # sorted() — does NOT modify original, returns a NEW sorted list
# nums2 = [5, 2, 8, 1]
# result = sorted(nums2)
# print
# print(nums2)     # [5, 2, 8, 1]  → unchanged!
# print(result)    # [1, 2, 5, 8]  → new list


# """Shallow copy trap: this causes very confusing bugs"""
# a =[1,2,3]
# b=a      # b is NOT a copy — it points to the SAME list!
# b.append(12)
# print(a) # [1, 2, 3, 12]  → a changed too! Surprised?

# #To avoid this trap, create an actual copy:
# b=a.copy()  # or: b = a[:]  or  b = list(a)
# b.append(14)
# print(b) # [1, 2, 3, 14] 
# print(a) # [1, 2, 3] → unchanged! Correct!
# """This happens because variables holding lists store a reference (a pointer to the list in memory), not the list itself. We'll go deeper on this in Level 4 — for now, just remember: = does NOT copy a list."""


# # Nested lists (2D lists) — essential for grid/matrix problems:
# grid = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# print(grid[0])       # [1, 2, 3]   → first row
# print(grid[0][2])    # 3            → row 0, column 2
# print(grid[1][1])    # 5            → row 1, column 1

# # Looping through a 2D list:
# for row in grid:
#     for val in row:
#         print(val, end=" ")
# # Output: 1 2 3 4 5 6 7 8 9

# #Looping over a list — three common ways:
# nums = [10, 20, 30]

# for n in nums:                    # gives you the VALUE
#     print(n)

# for i in range(len(nums)):        # gives you the INDEX
#     print(i, nums[i])

# for i, n in enumerate(nums):      # gives you BOTH index and value (cleanest)
#     print(i, n)

# #enumerate() is used constantly in DSA — learn to reach for it whenever you need both index and value.


#Practice

common = input("Enter the string: ").lower()
vowels = ['a', 'e', 'i', 'o', 'u']
count = 0
for ch in common:
    if ch in vowels:
        count += 1
print(count)


reverse_string= common[::-1]
if common==reverse_string:
    print("yes same")
else:
    print("no")


num_list = [12,434,2,45,2,1]
num_list.sort()
print(num_list[-1])

"""This finds the max, but I specifically asked you to do it with a loop, using the "track the best so far" pattern — because .sort() is O(n log n) while a single loop is O(n), and interviewers will ask "can you do this in one pass without sorting?""""

num_list = [12, 434, 2, 45, 2, 1]
biggest = num_list[0]
for n in num_list:
    if n > biggest:
        biggest = n
print(biggest)   

# This is a classic, important bug pattern to remember: never remove/insert from a list while iterating over it directly.
list2 = [1, 2, 2, 3, 4, 4, 4, 5]
result = []
for val in list2:
    if val not in result:
        result.append(val)
print(result)



grid2 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

sum_list = []
for row in grid2:
    individual_sum = 0        # reset for EACH row
    for col in row:
        individual_sum += col
    sum_list.append(individual_sum)
print(sum_list)   # [6, 15, 24]
        

sente=" hello india"
sente= sente.strip()
sente.split()
for i in sente:
    print(sente.title())

sente = " hello india"
sente = sente.strip()          # "hello india"
words = sente.split()           # ["hello", "india"]

result = []
for word in words:
    new_word = word[0].upper() + word[1:]   # capitalize first letter, keep rest
    result.append(new_word)

final = " ".join(result)
print(final)   # "Hello India"