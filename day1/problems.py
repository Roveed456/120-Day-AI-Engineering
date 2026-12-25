name = "Roveed Siddiqui"


# 1 Reverse a string without using [::-1

reverse_name = "".join(reversed(name))   

print(reverse_name)

# 2 Count the vowels in a sentence


def count_vowels(sentence):
    count = 0
    for char in sentence.lower():
        if char in "aeiou":
            count +=1
    return count        


print(count_vowels("hello world"))



#3 Check whether a word is a palindrome


def is_palindrome(word):
    word = word.lower()
    return word == "".join(reversed(word))

print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False



# 4 Find the largest and second largest number in a list without sort() 

list_numbers = [3, 5, 1, 8, 2, 7]

largest = list_numbers[0]

for n in list_numbers:
    if n > largest:
        largest = n

second_largest = list_numbers[0]
for n in list_numbers:
    if n > second_largest and n != largest:
        second_largest = n

print("Largest number:", largest)
print("Second largest number:", second_largest)



# 5 Remove duplicates but keep the order

list_with_duplicates = [1, 2, 3, 2, 4, 1, 5]

sorted_list = []

for n in list_with_duplicates:
    if n not in sorted_list:
        sorted_list.append(n)


print(sorted_list) 



# 6 Count how often each word appears

sentence = "This is a test. This test is only a test."
words = sentence.lower().split()
word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else: 
        word_count[word] = 1

print(word_count)




# 7 FizzBuzz from 1 to 50


for i in range(1 , 51):
    if i % 3 == 0 and i % 5 ==0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)                



# 8 Multiplication table

for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i} x {j} = {i*j}")
    print()  # Print a blank line after each table


# 9 Merge two dicts and add the values

a = {'a': 1, 'b': 2, 'c': 3}
b = {'a': 4, 'b': 5, 'd': 6}

result = {}

for key in a:
    result[key] = a[key]

for key in b:
    if key in result:
        result[key] += b[key]
    else:
        result[key] = b[key]


print(result)


a = {'a': 1, 'b': 2, 'c': 3}
b = {'a': 4, 'b': 5, 'd': 6 }




# 10 Topper and average

students = [
    {"name": "Alice", "marks": 85},
    {"name": "Bob", "marks": 92},
    {"name": "Charlie", "marks": 78},
    {"name": "Diana", "marks": 96},
    {"name": "Eve", "marks": 88}
]

topper = students[0]
total_marks = 0

for student in students:
    total_marks += student["marks"]
    if student["marks"] > topper["marks"]:
        topper = student

average = total_marks / len(students)

print(f"Topper: {topper['name'] } with marks {topper['marks']}")
print(f"Average: {average}")