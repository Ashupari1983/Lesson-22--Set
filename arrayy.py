import array as arr

array1 = arr.array('i',[1,2,3,4,2,5])
print('Original array:',str(array1))

print('The number of times 2 appears in array1 is:',array1.count(2))

array1.reverse()
print('Reversed array:',array1)