data = [
    ['Name', 'Age'],
    ['Amit', 30],
    ['Neha', 28],
    ['Raj', 35],
    ['Sita', 32],
    ['Ravi', 25]
]#2 list declaration
# A list is a collection of items that are ordered and changeable. In Python, lists are written with square brackets [] 
# and can contain elements of different data types, including other lists. Lists are mutable, meaning you can modify them after 
# their creation by adding, removing, or changing elements.
total_age = sum(x[1] for x in data[1:])
greaterage = [x for x in data[1:] if x[1] > 30]
for x in data[1:]:# this is slicing which removed header from the list
    print('hello ',x[0])# this is for displaying name only
    print('Age: ',x[1])# this is for displaying age only
count=len(data)-1
print('Total records: ', count)
print('Total Age: ', total_age)
average_age = total_age / count
print("Average Age:", average_age)
for person in greaterage:
    print(person[0])#for displaying name only
print("Age greater than 30: ",greaterage[0])
new_data = [data[0]] + [[x[0], x[1] + 1] for x in data[1:]]

print("Original Data:", data)
print("New Data with increased age:", new_data)

