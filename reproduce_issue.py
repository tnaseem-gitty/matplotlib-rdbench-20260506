import matplotlib.pyplot as plt

# Test case 1: Removing an artist
f1, a1 = plt.subplots()
l1, = a1.plot([1, 2])
l1.remove()
print("After remove():", l1.axes)

# Test case 2: Clearing the axes
f2, a2 = plt.subplots()
l2, = a2.plot([1, 2])
a2.cla()
print("After cla():", l2.axes)

# Test case 3: Clearing the figure
f3, a3 = plt.subplots()
l3, = a3.plot([1, 2])
plt.clf()
print("After clf():", l3.axes)
print("After clf():", l3.figure)

print("Script completed successfully.")
