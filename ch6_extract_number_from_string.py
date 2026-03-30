# Use find and string slicing to extract the portion of the string after the colon character and then use the float function to convert the extracted string into a floating point number.

str = 'X-DSPAM-Confidence: 0.8475'

colon_pos = str.find(':')
num_str = str[colon_pos+2:]
num = float(num_str)

print(num)