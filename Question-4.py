# Exception Handling in Python: Avoiding Index Errors

list1 = [10, 20, 30, 40]
print("List:", list1)

try:
    print("Element at index 5:", list1[5])
except IndexError:
    print("You're out of list range")
