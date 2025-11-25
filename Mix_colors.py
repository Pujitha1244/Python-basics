color1 = input("Enter 1st color (Red, Blue, Yellow):").lower()
color2 = input("Enter 2nd color (Red, Blue, Yellow):").lower()

# if color1 == 'red' and color2 == 'blue' or color2 == 'red' and color1 == 'blue':
#     print('Purple')

# or

colors = [color1, color2]

print(f"let's mix {color1} and {color2}")

if 'red' in colors and 'blue' in colors:
    print('Purple')
elif 'red' in colors and 'yellow' in colors:
    print('Orange')
elif 'blue' in colors and 'yellow' in colors:
    print('Green')
else:
    print('Invalid Color Combination please use red or blue or yellow')
  