# Write a program to prompt the user for hours and rate per hour to compute gross pay.

hours_input = input('Enter Hours: ')
hours = float(hours_input)

rate_input = input('Enter Rate: ')
rate = float(rate_input)

pay = hours * rate

print('Pay:', pay)