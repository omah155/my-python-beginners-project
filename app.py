# print('hello world')

# print('we are late')


# # variables 

# name = 'david'

# # print variables 

# print(name)

# age = 13

# print (age)

# email = 'geor23hy@gmail.com'

# print (email)



# print(f"My name is {name},and am {age},and my email {email}")




# janesApple = 4

# print (janesApple)

# def janeBobApples(lastname):

#     # This is where the main instruction will reside

#     print(lastname)

# janeBobApples('kyle')  
# janeBobApples('wilson')  
# janeBobApples('Abhisek')  
# janeBobApples('Del')  
# janeBobApples('George')  

# bobApple = 2

# print (bobApple)


# janesApple = 8
# print (janesApple)

# bobApple = 4
# print (bobApple)




class Employee:
    def __init__(self, username, surname, pay):
        self.username = username
        self.surname = surname
        self.pay = pay

    def fullname(self):
        return f'my fullname is {self.username} and my surname is {self.surname} and my salary is {self.pay}'

    def annual_salary_with_bonus(self):
        bonus = self.pay * 0.5  # 50% bonus
        return (self.pay * 12) + bonus  # Annual salary (monthly * 12) + bonus


emp_1 = Employee('kyle', 'wilson', 5000)
print(emp_1.username)
print(emp_1.fullname())
print(f"Annual salary with bonus: {emp_1.annual_salary_with_bonus()}")

emp_2 = Employee('morgan', 'smith', 6000)
print(emp_2.username)
print(emp_2.fullname())
print(f"Annual salary with bonus: {emp_2.annual_salary_with_bonus()}")

emp_3 = Employee('jessica', 'hasel', 4000)
print(emp_3.username)
print(f"Annual salary with bonus: {emp_3.annual_salary_with_bonus()}")

emp_4 = Employee('vero', 'sophia', 1000)
print(emp_4.username)
print(f"Annual salary with bonus: {emp_4.annual_salary_with_bonus()}")