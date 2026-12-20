# Dictionary: Sort a Dictionary by Keys and Values

dictionary = {
    'banana': 'yellow',
    'apple': 'red',
    'grape': 'purple',
    'cherry': 'crimson',
    'kiwi': 'green',
}

sorted_by_keys = dict(sorted(dictionary.items()))
sorted_by_values = dict(sorted(dictionary.items(), key=lambda item: item[1]))

print("Original Dictionary:", dictionary)
print("Sorted by Keys:", sorted_by_keys)
print("Sorted by Values:", sorted_by_values)
