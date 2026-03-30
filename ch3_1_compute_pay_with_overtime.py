# Rewrite your pay computation to give the employee 1.5 times the hourly rate for hours worked above 40 hours.

hours_input = input('Enter Hours: ')
hours = float(hours_input)

rate_input = input('Enter Rate: ')
rate = float(rate_input)

if hours > 40:
    pay = 40 * rate + (hours - 40) * (1.5 * rate)
else:
    pay = hours * rate

print('Pay:', pay)