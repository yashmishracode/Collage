# 1) Write a program in Python using list to segregate odd and even
# numbers in odd and even list.

numbers = [10, 15, 20, 25, 30, 35, 40]
odd = []
even = []

for i in numbers:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Odd numbers:", odd)
print("Even numbers:", even)


# 2) Write a program in Python using list to print common elements
# from both lists.

list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

common = []

for i in list1:
    if i in list2:
        common.append(i)

print("Common elements:", common)


# 3) Write a program to find Strong, Happy and Armstrong numbers
# from 1 to 5000000 and store them in separate dictionary keys.

import math

strong = []
happy = []
armstrong = []

for n in range(1, 5000001):

    # Strong Number
    if sum(math.factorial(int(d)) for d in str(n)) == n:
        strong.append(n)

    # Happy Number
    temp = n
    seen = set()

    while temp != 1 and temp not in seen:
        seen.add(temp)
        temp = sum(int(d) ** 2 for d in str(temp))

    if temp == 1:
        happy.append(n)

    # Armstrong Number
    digits = str(n)
    power = len(digits)

    if sum(int(d) ** power for d in digits) == n:
        armstrong.append(n)

result = {
    "Strong": strong,
    "Happy": happy,
    "Armstrong": armstrong
}

print(result)


# 4) WAP to convert uppercase characters to lowercase
# and store into tuple (without using built-in function).

s = "HELLO WORLD"
result = []

for ch in s:
    if ch >= 'A' and ch <= 'Z':
        ch = chr(ord(ch) + 32)
    result.append(ch)

t = tuple(result)

print("Tuple:", t)


# 5) Write a Python script to count the unique values in the list.

lst = [1, 2, 3, 2, 4, 1, 5, 6, 5]

unique = []

for i in lst:
    if i not in unique:
        unique.append(i)

print("Unique values:", unique)
print("Count:", len(unique))


# 6) Write a Python script to extract words starting with K
# in String List.

words = ["King", "Apple", "Kite", "Ball", "Kumar", "Cat"]

result = []

for i in words:
    if i[0] == 'K' or i[0] == 'k':
        result.append(i)

print("Words starting with K:", result)


# 7) Write a Python script to filter the List of String whose
# index in the second List contains the given Substring.

test_list1 = ["Gfg", "not", "best"]
test_list2 = ["yes", "noo", "its yes"]
sub_str = "yes"

result = []

for i in range(len(test_list2)):
    if sub_str in test_list2[i]:
        result.append(test_list1[i])

print("Output:", result)


# 8) Write a Python script for Skew Nested Tuple Summation.

test_tup = (5, (6, (1, (9, None))))

total = 0

while test_tup != None:
    total = total + test_tup[0]
    test_tup = test_tup[1]

print("Sum:", total)


# 9) Grade Calculator using Assignment, Test and Lab marks.

Yogit = {
    "name": "Yogit",
    "assignment": [80, 50, 40, 20],
    "test": [75, 75],
    "lab": [78.20, 77.20]
}

assignment = sum(Yogit["assignment"]) / len(Yogit["assignment"])
test = sum(Yogit["test"]) / len(Yogit["test"])
lab = sum(Yogit["lab"]) / len(Yogit["lab"])

average = assignment * 0.10 + test * 0.70 + lab * 0.20

if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"

print("Average marks of", Yogit["name"], "is:", round(average, 2))
print("Letter Grade of", Yogit["name"], "is:", grade)


# 10) Convert two lists into a dictionary.

keys = ['Ten', 'Twenty', 'Thirty']
values = [10, 20, 30]

result = {}

for i in range(len(keys)):
    result[keys[i]] = values[i]

print(result)


# 11) Write a Python program to concatenate two dictionaries
# to create a new one.

dict1 = {"Name": "Ram", "Age": 23}
dict2 = {"City": "Salem", "Gender": "Male"}

result = dict1.copy()
result.update(dict2)

print("Concatenated Dictionary:", result)


# 12) Write a Python program to check whether a given key
# already exists in a dictionary.

data = {"Name": "Ram", "Age": 23}

key = "Name"

if key in data:
    print("Key is Available in the Dictionary")
else:
    print("Key is Not Available in the Dictionary")