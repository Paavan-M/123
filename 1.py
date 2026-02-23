import array as arr
array1 = []
n = int(input('Number of elements you want to add in the array:')) 
for i in range(n):
    element = input(f'Type the {i+1} element of the array:')
    array1.append(element)

print('The elements of the array will be:')
for number in array1:
    print(number)
print("The array will be:")
print(array1)