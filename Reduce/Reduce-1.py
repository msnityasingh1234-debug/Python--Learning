#The reduce function applies the function to the first two elements in the iterable and then applies the function to the result and the next element, and so on. 
# The reduce function returns the final result.

from functools import reduce

number = [1,2,3,4,5,6,7,8,9,0]
l = reduce(lambda x,y:x+y,number)
print(l)