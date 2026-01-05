empty= []
print()

#index
numbers= [1,2,3,4,5]
print(numbers[2])

#slicing
print(numbers[2:4])

numbers.append(9)
print("List after append operation: ",numbers)
numbers.insert(3,7)
print("List after insert operator: ",numbers)
numbers.pop(1)
print("list after pop operation: ",numbers)
numbers.remove(3)
print("List after remove operator: ",numbers)

#use*
a= [1,2,3]*6
print(a)

#inverse the given list
b= [1,3,5,7,9,11]

b= b[::-1]
print(b)