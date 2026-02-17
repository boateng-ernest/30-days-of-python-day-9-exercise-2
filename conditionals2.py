#30 days of python - day  9,exercise 2

#Q1
grade = float(input('Enter grade: '))

if 80 <= grade <= 100:
    print('A')
elif 70 <= grade <= 79:
    print('B')
elif 60 <= grade <= 69:
    print('C')
elif 50 <= grade <= 59:
    print('D')
elif 0 <= grade <= 49:
    print('F')
else:
    print("Invalid grade")

#Q2
# Lists of months
autumn = ['september', 'october', 'november']
winter = ['december', 'january', 'february']
spring = ['march', 'april', 'may']
summer = ['june', 'july', 'august']

# User input
month = input("Enter a month: ").lower()

# Checking season
if month in autumn:
    print("Autumn")
elif month in winter:
    print("Winter")
elif month in spring:
    print("Spring")
elif month in summer:
    print("Summer")
else:
    print("Invalid month")

#Q3
fruits = ['banana', 'orange', 'mango', 'lemon']

fruit = input("Enter a fruit: ").lower()

if fruit in fruits:
    print("That fruit already exist in the list")
else:
    fruits += [fruit]
    print("Updated list:", fruits)