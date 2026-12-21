# print("Hellow Duniya")
# print('Hi Im Hsreesh im a full stack developer learning AI for ' \
# 'the first time instead of using ai')                                       
# print("I want to learn how to build AI models from scratch and " \
# "understand the underlying concepts.")
# # 29:25 pause

import requests

# Download a web page
response = requests.get("https://api.github.com")
print(response.status_code)  # Should print 200

# 50:00min 

"""""

this is a multiline comment 
after the 50min i have learnt 
indentations
PEP8
variables 
naming conventions
packages
data types
math operators
"""""
opearatorsd= 12+12-21*21+417/1

opearatorsd

name='harry'
dummy="doom"
my_long_name="""harry 
lorem impsumernfhauewrgibnauekjrwgvaewsdfkvanugkawbesfswaeshiqwudhwbei
putter """

print(my_long_name)


long_dash = "-"*20
print(len(long_dash))

age =24
can_vote= age>=18

# Logical operators 

has_licence = True
drunk = False
can_drive= age>=18 and has_licence and not drunk
 

print(can_drive)

owner = 'Hareesh'
greeting = f'good morning {owner}'

print(greeting)


# Day2

temp = 26

if temp >30:
    print('its very hot dude')
elif temp >25:
    print('its kind of hot')
else:
    print('Pretty nice weather')


score = 5

if score >= 90:
    print("A - Excellent!")
elif score >= 80:
    print("B - Good job!")
elif score >= 70:
    print("C - Keep it up!")
else:
    print("F - Need improvement")

has_ticket = False
age = 2

if has_ticket:
    if age > 18:
        print("Enjoy the movie")
    else:
        print("Bro, you don't have permission to watch this movie")
else:
    print("Please buy the ticket at the counter")


    # LOOPS 
    # 1 For loop
    number = 2

    for i in range(5):
        print(i)


        # Count from 1 to 5
for i in range(1, 6):
    print(i)
# Output: 1, 2, 3, 4, 5

# Count by 2s
for i in range(0, 10, 2):
    print(i)
# Output: 0, 2, 4, 6, 8


# Data Structures 
  # 1 Lists 

    fruits = ['apple','banana','kiwi']
    number= [1,2,3,4,5,6,7,8,9]
    mixed_list= [age,has_ticket,True,2.12,33]

    # Accessing from the list 
    print(fruits[-3])

    # slicing
    print(fruits[0:2])
    print(fruits[1:])

    # changingg in the list 
    added_fruit = fruits[0]='mango'
    print(fruits)

    fruits.append('Grapes')
    print(fruits)

    fruits.insert(2,'chikku')
    print(fruits)

    fruits.pop()
    print(fruits)

    fruits.remove('chikku')
    print(fruits)

    del fruits[0]
    print(fruits)

   # List Methods 

    runs =[1,4,5,6,2,5,3,1,2]  

    # informationn of runs 
    print(len(runs))

    print(runs.count(1)) # it shows how many one's are there in that array 

    print(runs.index(6)) # it shows the index of the passed value
    runs.sort()
    print(runs)

    runs.remove(5)
    print(runs)

    runs.reverse()
    print(runs)

    copied_runs= runs.copy()
    print(copied_runs)

    # Checking the lists 

    if 'apple' in fruits:
        print('found apple')
    else:
        print('unable to find the apple')


        if fruits:
            print(f'there are some fruits{fruits}')
        else:
            print('fruit basket is empty ')



# Dictionaries // are nothing but a objects in js

person = {
    "name":"Henry",
    "age":25,
   "city":"Bengaluru"
}
print(person['age'])
 #chnaging dictionary
person['licence']=True 
person['email']="hareeshkamble@email.com" #adding new values to dictionary

print(person.get('age'))

person['gender']="male"
del person['gender']
person.pop('age')
person.clear()
print(person) 

 # dictionary methods
person = {"name": "Alice", "age": 30, "city": "New York"}

print(person.keys()) #to get all the keys
print(person.values()) # to get all the valuesss
print(person.items()) #to get a separate group items like dict_items([('name', 'Alice'), ('age', 30),

person.pop('name')

if "name" in person:
    print('person has a name')
else:
    print('omg this person has no name')

person.update({'age':'101','job':'software engineer'})


 #nested dictionaries
students = {
    "alice": {"age": 20, "grade": "A"},
    "bob": {"age": 21, "grade": "B"},
    "charlie": {"age": 19, "grade": "A"}
}

print(students["alice"]["grade"])
print(students["charlie"])



# TUPLES

#tuples are immutable and nothing but a constants 

empty =()
rgb=(303,342,123)
rgb[0]=302 # throws an error 


#SETS 

# Empty set (careful!)
empty_set = set()  # NOT {} - that's a dict!

# Set with values - both ways work
numbers = {1, 2, 3, 4, 5}
fruits = set(["apple", "banana", "orange"])

# From a list (removes duplicates)
scores = [85, 90, 85, 92, 90]
unique_scores = set(scores)  # {85, 90, 92}

