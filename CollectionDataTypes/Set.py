# empty_set = set()
# set_items = {1,2,3,4,5,6,7,8,9,1,2,3} # Duplicates will be removed
# print(set_items)


# Convert List/Tuple to Set
# list_data = [1,2,3,4,5,6,7,8,9,1,2,3]
# set_from_list = set(list_data)
# unique_listData = list(set_from_list)
# print('set_from_list:', set_from_list)
# print('unique_listData:', unique_listData)



# tuple_data = (1,2,3,4,5,6,7,8,9,1,2,3)
# set_from_tuple = set(tuple_data)
# unique_tupleData = tuple(set_from_tuple)
# print('set_from_tuple:', set_from_tuple)
# print('unique_tupleData:', unique_tupleData)



# Set Methods (Built-in Functions)
# items = {10,20,30,'AB','BA','AB',True,False,10}

# copy_set = items.copy() # Copy a set
# # items.clear() # Clear all items in the set
# removed = items.pop() # Remove a random item from the set
# items.remove('AB') # Remove specific item from the set(Error if item not found)
# items.discard('BA') # Remove specific item from the set(No error if item not found)
# items.add('NewItem') # Add new item to the set
# print('items:', items)
# print('copy_set:', copy_set)


# Set Methods: Compare Sets
# a = {1,2,3,4}
# b = {3,4,5,6}

# print('Union:', a.union(b))            # Combine two sets
# print('Intersection:', a.intersection(b))  # Common items in both sets
# print('Difference (a-b):', a.difference(b)) # Items in a but not in b
# print('Difference (b-a):', b.difference(a)) # Items in b but not in a
# print('Symmetric Difference:', a.symmetric_difference(b)) # Items in either set but not in both
# print('Is a subset of b?:', a.issubset(b))  # Check if a is subset of b
# print('Is a superset of b?:', a.issuperset(b))  # Check if a is superset of b or is set a compleately inside b
# print('Are a and b disjoint?:', a.isdisjoint(b))  # Check if a and b have no items in common


#  Popular functions with sets
set_data = {90,20,30,40,50}
print(len(set_data))
print(min(set_data))
print(max(set_data))
print(sum(set_data))
print(sorted(set_data))