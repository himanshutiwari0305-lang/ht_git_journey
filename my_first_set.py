my_set = {1, 2, 3, 4}#one way of creating a set. 
# A set is a collection of unique elements. It is unordered, meaning that the items do not have a defined order, and it does not allow duplicate values. Sets are mutable, allowing you to add or remove elements after creation.
# Sets are defined using curly braces {} or the set() constructor.
#my_set = set([1, 2, 2, 3])#another value of creating a set, also duplicate values are not allowed and will not print repeated values
my_set.add(5)# 2. Add a new value
#my_set.remove(6)  # Will give error if 6 not found in the set
my_set.discard(6) # Safe remove — no error if not found
a = {1, 2, 3}
b = {3, 4, 5}

print(a.union(b))       # {1, 2, 3, 4, 5}
print(a.intersection(b))# {3}
print(a.difference(b))  # {1, 2}#These are very useful when comparing values — like finding new or missing records between two data sets.