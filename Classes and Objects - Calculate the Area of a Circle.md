# Classes and Objects in Python: Calculate the Area of a Circle

## 🎯 Aim
To write a Python program that calculates the **area of a circle** based on the radius provided by the user. This program uses a class named `cse` and a method `mech` to perform the calculation.

## 🧠 Algorithm
1. **Get user input**: Take the radius of the circle as input from the user.
2. **Define the class**: Create a class named `cse`.
3. **Define the method**: Inside the class, define the method `mech` to calculate the area of the circle using the formula:  
   Area = pi *r^2 
4. **Execute the program**: Create an object of the class and call the method with the radius value.

## 🧾 Program

Source file: [`Question-1.py`](Question-1.py)

```python
# Classes and Objects in Python: Calculate the Area of a Circle

import math


class cse:
    def mech(self, radius):
        area = math.pi * (radius ** 2)
        print(f"Area of the circle with radius {radius} is: {area:.2f}")


r = float(input("Enter the radius of the circle: "))
obj = cse()
obj.mech(r)
```


## Output

```text
Enter the radius of the circle: 5
Area of the circle with radius 5.0 is: 78.54
```

![Question-1 Output Screenshot](screenshots/Question-1.png)


## Result

Thus, the Python program to calculate the area of a circle using classes and objects was executed successfully and the output was verified.
