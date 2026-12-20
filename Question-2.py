# Dictionary Operations in Python: Merging Two Dictionaries

dict1 = {'a': 1, 'b': 2, 'c': 3}
dict2 = {'b': 20, 'd': 4, 'e': 5}


def merge():
    merged = {**dict1, **dict2}
    return merged


print("Dictionary 1:", dict1)
print("Dictionary 2:", dict2)
print("Merged Dictionary:", merge())
