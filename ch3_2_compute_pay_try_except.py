# Rewrite your pay program using try and except so that your program handles non-numeric input gracefully by printing a message and exiting the program.

hours_input = input('Enter Hours: ')
try:
    hours = float(hours_input)
except:
    print('Error, please enter numeric input')
    exit()

rate_input = input('Enter Rate: ')
try:
    rate = float(rate_input)
except:
    print('Error, please enter numeric input')
    exit()

if hours > 40:
    pay = 40 * rate + (hours - 40) * (1.5 * rate)
else:
    pay = hours * rate

print('Pay:', pay)