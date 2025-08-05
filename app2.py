
# variable assignments

x=5
name = 'alice'
price = 19.99
is_valid = 'true'


# variables are used to store data values    

# key points about variables 
#  variables can contain letters, numbers and under scores 
#  cannot start with numbers only letters 
#  they are case sensitive (age, Age, AGE) are different 
#  it should use descriptive names  (preffered over short names like y x


#  BASIC DATA TYPES IN PYTHON 
# int(can be any posive or negative numbers)
age = 25 
temprature = -10.
#  floating (floating point numbers with decimals)  
pl = 3.14, 
height = 1.85
#  boolean (it represents true values)  
True or False 
# string : these are sequence of unicode of characters  
greatings = 'hello world' 
name = 'alice' 
#   list: these data types allows to store multiple values 
fruit = ['oranges', 'bannana',  'apple']

# ACCESSING VALUES FROM LIST(HARDCODEDLY)
print(fruit[0])
 
print(fruit[1])

print( fruit[2])

# MODIFYING LIST IN PYTHON


fruit = [0,1, 2,]
fruit.remove(1)  # Removes the first '2'
print(fruit)    # Output: [0, 2,]

fruit.append('grape')

print(fruit)

fruit.append('peanaple')

print(fruit)

# append to end of list 
my_list = [1,2,3,5,7]


databio = ['grape','mango','groundnut','orange','sweet']
databio.remove('mango')  # Removes the first 'mango'
print(databio)   # Output: ['grape','groundnut','orange','sweet']

# deleting values from the list


#  topples are immutable 
#  topples : the topple is an ordered and finite list of element in various field of intreast including computer 
fruit =('grape', 'mango', 'groundnut','orange')

details =['grape','mango','groundnut','orange','sweet']

for newversiondetails in details:

    print(newversiondetails)

#  evaluate your logic with this forloop block

# LOOP IN PYTHON
# ACCESSING VALUES FROM LIST(EFFICIENTLY USING LOOP IN PYTHON)

peopleInfo = ['Gabriel', True, 6, 6.7,'house' ]


for newVersionPeopleInfo in peopleInfo:

    print(newVersionPeopleInfo)

    # Evaluate your Logic within this forLoop Block



# FUNCTIONS IN PYTHON

# FUNCTIONS IN PYTHON ALLOWS US TO REUSE OUR  CODE. in oter words it does things efficently for us.
# fuctions basicaly has two features

# 1) the fuction definition :
# fuction definition is a block of code or a block of statement that instruct the computer to do somethig and this is called statement 

#  2) fuction invocation:
# these involes calling the fuction by the name you gaVE THE funtion.
# and you each time you want the function to carry such an instruction in the function definition then we eed now to invoke the fuction.


def add(x, y):
    
    print(x + y)


add(7, 7)

    # RETURN STATEMENT
#     this is what helps us save a value that a fuction returns 
def multiply(sum1, sum2):
    # print(sum1 * sum2)
    return sum1 * sum2

totalSum = multiply(2,14)

print(totalSum)

lastname = 'Gift'

print(lastname)


def  sqaureroot(level1):

    # print(level1**2)

    return level1**2


firstName = sqaureroot(64)

print(firstName)

# if statement : this an action based on certain condition. it execute certain 
if False :
    print('james welcome')
else:
    print('sorry james you dont qualify for this')

age2 = 19
if age2 <24:
    print('you are small')
else:
    print('its for martured people')    

username = 'james'
if username =='tom':
    print(f'wow welcome {username}')
elif username == 'martha':
        print(f'{username} we consider you')
else:
    print('i decline')