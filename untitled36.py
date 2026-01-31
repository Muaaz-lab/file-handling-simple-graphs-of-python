import os
if os.path.exists("important.txt"):
    print("File exists")
else:
    print("File does not exist")
    
with open('important.txt', 'r') as f:
    content = f.read()
# File is automatically closed here
import numpy as np
arr = np.array([1, 2, 3])
import matplotlib.pyplot as plt
plt.plot([1, 2, 3], [4, 5, 6])
plt.savefig('my_plot.png')
import matplotlib.pyplot as plt
plt.plot([1, 2, 3], [4, 5, 6])
plt.xlabel('Time (s)')
plt.ylabel('Position (m)')
plt.show()
# mymodule.py
def my_function():
    print("Function called")

if __name__ == '__main__':
    print("Script run directly")
    my_function()
import numpy as np
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

c = a + b          # Option A
d = np.add(a, b)   # Option C