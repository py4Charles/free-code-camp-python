# symbols used to perform operations on values and-
# the variables that hold them

# ----- Assignment operator -----
# name = 'Dave'

meaning = 42
# meaning += 1 #increment by 1
# meaning -= 1 #decrement by 1
# meaning *= 10 #multiply by 10
# meaning /= 10 #divide by 10
# print(meaning)

# ----- Comparison operator -----
# ans = 42 == 41
# ans = 42 != 41
# ans = 42 < 41
# ans = 42 > 41
# ans = 41 >= 41
# ans = 41 <= 41
# print(ans)

# ----- Boolean operation -----
x = True
y = False
z = True

# ----- not -----
# ans = not x
# ans = not y
# print(ans)

# ----- and -----
# checks the first value (if true continue to next value)
# needs both values to be true

# ans = x and y
# ans = y and x 
# print(ans)

# ----- or -----
# checks the first value (if true it stops there)
# needs one value to be true

# ans = x or y
# ans = y or x 
# print(ans)


meaning = 43
print('')

# if meaning > 30:
#     print('Ok! good to go')
# else:
#     print('No! please go back')

# ----- ternary operator -----
# (result) if [condition] else [2nd result]
print('Ok! good to go') if meaning > 10 else print('No! please go back')