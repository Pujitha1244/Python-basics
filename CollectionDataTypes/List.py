# 90% of time we will be working on Lists

# list- Mutable - Ordered - Collection
# Tuple - Immutable - ordered - collection
# Set - unique - Mutable -Unordered - collection
# Dict - Mapped -Mutable - Ordered* - Collection

# Mutable : We can make changes
# Immutable : cannot make changes


# empty_list = [] # or list()
# my_list = ['wall','floor','roof','ceiling']

# Get single list item
# print(my_list)
# print(my_list[2])
# print(my_list[-1])

# Get multiple Items from List
# my_list = ['wall','floor','roof','ceiling','wall2','floor2','roof2','ceiling2']
# # print(my_list[:2])  # Get Untill 2nd (exclu)
# # print(my_list[1:4])  # get from First (include) untill 4th(excluding)
# # print(my_list[2:])  # get From 2nd Item (inclued)
# print(my_list[::2])  # Get every 2nd item
# print(my_list[2:6:2])  # get every 2nd item from 2nd include and 6 exclude
# print(my_list[::-1])  # Reverse the List


# Membership Operators
# my_list = ['wall','floor','roof','ceiling']
# print("wall" in my_list)
# print("wall" not in my_list)


# Popular functions in List
# my_list = ['wall','floor','roof','ceiling']
# print(len(my_list))
# print(sorted(my_list))
# numbers = [19,20,30,40,50]
# print(sum(numbers))
# print(min(numbers))
# print(max(numbers))


# List Methods
# my_list = ['wall','floor','roof','ceiling']
# my_list2 = ['door', 'window']
# my_list.append('door')
# my_list.append('Window')
# my_list += my_list2 # my_list.extend(my_list2) Both are same

# my_list.sort()

# print(my_list.count('door'))
# print(my_list.index('door'))
# my_list.insert(2,'sofa')

# my_list.remove('door')
# print(my_list)

# item = my_list.pop()
# print('new list',my_list)
# print(item)
# my_list.reverse()
# print(my_list)

# my_list.sort()
# print(sorted(my_list))



# copy
# my_list = ['wall','floor','roof','ceiling']
# x = my_list  # x is reference to the my_list not copying the list
# y = my_list.copy()  # Y is independent copy it cannot change if any change to my_list

# my_list.append('door')
# print(x)
# print(y)

# Relace
# my_list = ['wall','floor','roof','ceiling']
# my_list[2] = 'New Item'
# print(my_list)


# Nested Lists
# points = [[0,0,0],[2,2,0],[4,4,0],[6,6,0]]
# pt2 = points[2]
# print(points)
# print(pt2)
# print(pt2[1])

# loops
my_list = ['wall','floor','roof','ceiling']

for i in my_list:
 print(i)







