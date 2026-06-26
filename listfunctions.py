# SUM OF THE LIST
l=[1,2,3,4,5]
sum1=0
for i in range(len(l)):
    sum1+=l[i]
print("Sum:",sum1)

#Product of List
product=1
for i in range(len(l)):
    product*=l[i]
print("Product:",product)

#MAXIMUM value in the list
max1=0
for i in range(len(l)):
    if max1<l[i]:
        max1=l[i]
print("Maximum:",max1)

#MINIMUM value in the list
min1=l[0]
for i in range(len(l)):
    if min1>l[i]:
        min1=l[i]
print("Minimum:",min1)

#Length of list
count=0
for i in l:
    count+=1
print("Length:",count)
