## Import numpy first
import numpy as np

## array to store multiple list of data
stock = np.array([
    [5, 8, 2, 6], 
    [9, 1, 4, 3], 
    [7, 0, 6, 8]])

print(stock[1, 2])  # one value
# index in set of number of rows 1, and inside the rows 2

print(stock[0])     # a whole row
# index 0 raw which is the very first

print(stock[:, 1])  # a whole column
# index inside row to print whole column
# print(stock{[1, :]}) 
# index inside row to print whole row

print(stock[:1, 0])
# index inside row to print whole column but when :N the number of data in an array base on the indexed row
