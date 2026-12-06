#Exercises: Level 1
import math

#Declare a function add_two_numbers. It takes two parameters and it returns a sum.
def add_two_numbers(a,b):
    total = a + b
    return total
print(add_two_numbers(5,6))


#Area of a circle is calculated as follows: area = π x r x r. Write a function that calculates area_of_circle.
def area_of_circle(r):
    area = 3.1416*r*r
    return area
print('The area of a circle: ', area_of_circle(10))


#Write a function called add_all_nums which takes arbitrary number of arguments and sums all the arguments. 
#Check if all the list items are number types. If not do give a reasonable feedback.
def add_all_nums(*nums):
    total = 0
    for num in nums:
        #if not isinstance(num, (int, float)):
        if not type(num)== int or type(num)== float:
            return f"{num} is not a number "
        total += num
    return total
print(add_all_nums(4,5,6,10))
print(add_all_nums(4,5,'null',10))


#Temperature in °C can be converted to °F using this formula: °F = (°C x 9/5) + 32. 
# Write a function which converts °C to °F, convert_celsius_to-fahrenheit.
def convert_celsius_to_fahrenheit (C):
    F = (C*9/5) + 32
    return F
print (convert_celsius_to_fahrenheit(32))


#Write a function called check-season, it takes a month parameter and returns the season: Autumn, Winter, Spring or Summer.
def check_season(month):
    if month == 'December' or month == 'January' or month == 'February':
        return "Winter"
    elif month == 'September' or month == 'October' or month == 'November':
        return "Autumn "
    elif month == 'June' or month == 'July' or month == 'August':
        return "Summer"
    else:
        return "Spring"   
print(check_season("January"))


#Write a function called calculate_slope which return the slope of a linear equation
def calculate_slope(x1,y1,x2,y2):
    if x1==x2:
        return "undefine"
    slope = (y2 - y1)/(x2-x1)
    return slope
print(calculate_slope(2,6,10,3))


#Quadratic equation is calculated as follows: ax² + bx + c = 0. 
# Write a function which calculates solution set of a quadratic equation, solve_quadratic_eqn.
def solve_quadratic_eqn(a, b, c):

    if a == 0:
        return "This is not a quadratic equation."

    D = b**2 - 4*a*c
    if D > 0:
        x1 = (-b + math.sqrt(D)) / (2*a)
        x2 = (-b - math.sqrt(D)) / (2*a)
        return x1, x2

    elif D == 0:
        x = -b / (2*a)
        return x

    else:
        return "There are no real solutions."    
print(solve_quadratic_eqn(1, -5, 6))


#Declare a function named print_list. It takes a list as a parameter and it prints out each element of the list.
def print_list(nums):
    for n in nums:
        print(n)
fruits = [3,5,7]
print_list (fruits)


#Declare a function named reverse_list. 
#It takes an array as a parameter and it returns the reverse of the array (use loops).
def reverse_list(a):
    b= []
    v=-1
    for i in a:
        b.insert(v,i)
        v= v-1
    return b
print(reverse_list([4,6,8,3]))


#Declare a function named capitalize_list_items. 
#It takes a list as a parameter and it returns a capitalized list of items
food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
def capitalize_list_items(a):
    capitalized_list = []
    for i in a:
        capitalized_list.append(i.upper())
    return capitalized_list
print(capitalize_list_items(food_stuff))


#Declare a function named add_item. It takes a list and an item parameters.
#It returns a list with the item added at the end.
def add_item (a,b):
    a.append(b)
    return a
print(add_item([1,2,3,4],7))


#Declare a function named remove_item. It takes a list and an item parameters. 
# It returns a list with the item removed from it.
def remove_item(a,b):
    a.remove(b)
    return a
print(remove_item([1,2,3,4],2))


#Declare a function named sum_of_numbers. 
#It takes a number parameter and it adds all the numbers in that range.
def sum_of_numbers (a):
    total = 0
    for i in range (a+1):
        total += i
    return total
print (sum_of_numbers(5))


#Declare a function named sum_of_odds. 
#It takes a number parameter and it adds all the odd numbers in that range.
def sum_of_odds(a):
    total = 0
    for i in range(a+1):
        if i%2!=0:
            total += i
    return total
print(sum_of_odds(5))


#Declare a function named sum_of_even. 
#It takes a number parameter and it adds all the even numbers in that - range.
def sum_of_even(a):
    total = 0
    for i in range(a+1):
        if i%2 == 0:
            total += i
    return total
print(sum_of_even(5))


#Exercises: Level 2

#Declare a function named evens_and_odds . 
#It takes a positive integer as parameter and it counts number of evens and odds in the number.
def evens_and_odds (n):
    count_odds = 0
    count_evens = 0

    for i in range (n+1):
        if i%2== 0:
            count_evens += 1
        else:
            count_odds +=1
    print("The number of odds are", count_odds)
    print('The number of evens are', count_evens)

evens_and_odds(100)


#Call your function factorial, it takes a whole number as a parameter and it return a factorial of the number
def factorial(n):
    fact = 1
    for i in range (n):
        fact = fact*(i+1)
    return fact
print(factorial(3))


#Call your function is_empty, it takes a parameter and it checks if it is empty or not
def is_empty(value):
    if len(value) == 0:
        return True
    else:
        return False


#Write different functions which take lists. 
#They should calculate_mean, calculate_median, calculate_mode, calculate_range, calculate_variance, calculate_std (standard deviation).
