L= [1,6,8,4,0,3,7,5]
print("Original list: ", L)

sum= 0

for i in L:
    sum+= i

avg = sum/len(L)

print("The sum of all the numbers: ",sum)
print("The average of all the numbers: ",avg)

L.sort()

print("The smallest number: ",L[0])
print("The largest number: ", L[-1])