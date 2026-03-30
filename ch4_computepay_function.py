# Rewrite your pay computation with time-and-a-half for overtime and create a function called computepay which takes two parameters (hours and rate).

def computepay(hours, rate):
    if hours > 40:
        pay = 40 * rate + (hours - 40) * (1.5 * rate)
    else:
        pay = hours * rate
    return pay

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

print('Pay:', computepay(hours, rate))