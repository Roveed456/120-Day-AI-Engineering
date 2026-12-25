#Variables are used to store information that can be used later in the program. In this example, 
#we are storing the name and age of a character, as well as their gender.

character_name = "jhon"
character_age = 50

is_male = True


print(f"there once was a man {character_name}")
print(f"he was {character_age} years old")
if(is_male):
    print("he was a male")

character_name = "mike"
print(f"he liked the name {character_name}")


from posixpath import join


name = "Roveed Siddiqui"

print(name + " is a good boy")

print("Roveed \nSiddiqui")
print("Roveed \"Siddiqui")

# funtons used on strings

print(name.upper())
print(name.lower())
print(name.isupper())
print(name.islower())
print(name.upper().isupper())

print(len(name))
print(name[0])
print(name.index("R"))
print(name.replace("Roveed", "John"))
print(name.replace("Roveed", "Alex").upper())
print(name.replace("Roveed", "Nova").lower())

print(name.replace("Roveed", "Nova").upper().isupper())
print(name.replace("Roveed", "Nova").lower().isupper())


Lists

furits = ["apple", "banana", "cherry"]
lucky_numbers = [24, 88, 15, 16, 23, 42]
print(furits)
print(furits[0])
print(furits[1])
print(furits[2])
   # print (furits[-1])  this will print the last element of the list
print(furits[-1])
   # this will print the first two elements of the list 
print(furits[0:2])  
   # this will update the second element of the list to "kiwi"
furits[1] = "kiwi"
print(furits)


print(len(furits))

print(furits.append("orange"))

furits.insert(1, "grapes")
print(furits)
furits.remove("banana")
print(furits)
furits.pop()
print(furits)

furits.index("cherry")

print(furits.count("kiwi"))
print(furits.count("cherry"))


lucky_numbers.sort()
print(lucky_numbers)
lucky_numbers.reverse()
print(lucky_numbers)



print(furits.extend(lucky_numbers))


# functions

def say_hi(name):
    print(f"Hello {name}")

def cube(num):
    return num * num * num

def max_num(num1, num2, num3):
    if num1 >= num2 and num1 >= num3:
        return num1
    elif num2 >= num1 and num2 >= num3:
        return num2
    else:
        return num3    


# loops and if else statements

for letter in "Roveed":
    print(letter)

for index in range(5):
    print(index)

dowhile = 0
while dowhile < 5:
    print(dowhile)
    dowhile += 1    

dowhile = 0
while True: 
    print(dowhile)
    dowhile += 1
    if dowhile >= 5:
        break   

while dowhile < 5:
    print(dowhile)
    dowhile += 1

while dowhile < 5:
    if dowhile == 3:
        break
    print(dowhile)
    dowhile += 1


# dictionary

monthConversions = {
    "Jan": "January",
    "Feb": "February",
    "Mar": "March",
    "Apr": "April",
    "May": "May",
    "Jun": "June",
    "Jul": "July",
    "Aug": "August",
    "Sep": "September",
    "Oct": "October",
    11 : "November",
    12 : "December",
}



print(monthConversions["Jan"])
print(monthConversions[11])
print(monthConversions.get("Loe", "Not a valid key"))


