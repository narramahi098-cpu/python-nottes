import array
a= array.array('i',[5,10,15,20,25,30])
print(len(a))
print(sum(a))
print(max(a))
print(min(a))

import array
arr=array.array('i',[10,20,30,40,50,])
print("first element:", arr[0])
print("last element:",arr[-1])

import array
arr=array.array('i',[10,20,30,40,50,60,70])
slice_arr=arr[2:5]
print("sliced array:",slice_arr)

import array
arr=array.array('i',[10,20,30,40,50,60,70])
slice_arr=arr[-5:-2]
print("sliced array with negetive indices:slice_arr")

import array
arr=array.array('i',[10,20,30,40,50,60,70])
slice_arr=arr[1::2]
print("every second element:", slice_arr)

import array
ar=array.array('i',[5,10,15,20,25,30,])
# slice first 4 elements
slice_arr=arr[:4]
#calculate sum using a loop
total=0
for num in slice_arr:
    total += num
print("slice array:",slice_arr)
print("sum:",total)

import array 
numbers=array.array('i',[1,2,3,4,5])
reversed_arr=numbers[::1]
print("reversed array:",reversed_arr)

import array 
a = array.array('i',[1,2,3])
b = array.array('i',[4,5,6])
result=array.array('i',[a[i] + b[i] for i in range (len(a))])
print(result )
 


