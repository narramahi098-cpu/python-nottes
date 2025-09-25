##EXAMPLE #
for i in range(1,11):
    print(i)

#i starts from 1 and goes upto 5

for i in range(1,6):
    print("number:",i)

sum = 0
for i  in range(1,6): #Loop forom 1 to 5
    sum+= i #sum=sum+i
    print("Sum:",sum)

#Multiplication table for 5

number=int(input("enter a number"))
for i in range(1,11): #From 1 to 10
 
    print(number,"x",i,"=",number* i)

#print numbers in reverse (5 to 1)

for i in range(5,0,-1):
    #Start at 5, stop before 0, decrement by 1
    print(i)


#print squares of numbers from 1 to 5
for i in range(1,6):
    print("square of",i,"is",i*i)

    

fruits = ['apple', 'banana', 'mango']
print(fruits)

#adding an element
fruits.append('orange')
print(fruits)

#remove an element from the list
fruits = ['apple', 'banana', 'mango', 'grapes']
fruits.remove('banana')
print(fruits)

#changing an element
fruits = ['apple', 'banana', 'mango', 'grapes']
fruits[1] = 'grapes'
print(fruits)

#access elements from a list
fruits = ['apple', 'banana', 'mango', 'grapes']
print(fruits[0]) #first fruit
print(fruits[-1]) #last fruit

#sort the list
numbers = [5,2,9,1,7]
numbers.sort()
print(numbers) 

# Check if an element exit
fruits = ['apple', 'banana', 'mango']
if'grapes' in fruits:
    print("grapes are in the list")
else:
    print("grapes are not in the list")

# tuple indexing
fruits = ('apple', 'banana', 'mango', 'grapes', 'orange')
print(fruits[0])
print(fruits[2])
print(fruits[-1])
print(fruits[-2])

# fruits = ('apple', 'banana', 'mango', 'grapes', 'orange')
# ##slice from beging up to index 3
#print([::3])

# fruits = ('apple', 'banana', 'mango', 'grapes', 'orange')
# print(fruits[2:])  # slice from 2 to end

# fruits = ('apple', 'banana', 'mango', 'grapes', 'orange')
# print(fruits[2::])  #slice after every alternate element

# fruits = ('apple', 'banana', 'mango', 'grapes', 'orange')
# print(fruits[2::])  #slice from last to first in reverse

# count method
# syntax:  .count()
numbers = (1,2,3,2,1,2)
count_2 = numbers.count(2)
print(count_2)

# index method
fruits=('apple','banana','mango','apple')
index_apple=fruits.index('apple')
print(index_apple)

unique_numbers={1,2,3,4,2,1}
print(unique_numbers)
# adding element
unique_numbers.add(5)
print(unique_numbers)
# removing element
unique_numbers.remove(2)
print(unique_numbers)

# dictionary
student={
    'name':'uma mahesh',
    'age': '18',
    'grade':'a',
}

# add new key-value
student['course']= 'CS'
print(student)

# type conversations
#list -> tuple
my_list = [1,2,3,4]
my_tuple = tuple(my_list)
print(my_tuple)

#tuple - list
my_list = [1,2,3,4]
my_tuple = tuple(my_list)
print(my_tuple)

# tuple -> list
my_tuple = [5,6,7]
my_list = list(my_tuple)

#list-> set
my_list = [1,2,2,3,3,4]
my_set = set(my_list)
print(my_set)
print(type(my_set))

# set -. list
my_set = {10,20,30}
my_list = list(my_set)
print(my_list)
print(type(my_list))

# dictionary -> list of keys
student = {'name':'jhon','age':'20','grade':'A'}
keys_list = list(student.keys())
print(keys_list)
print(type(my_list))

# dictionary -> list of values
student = {'name':'jhon', 'age':'20', 'grade':'A'}
values_list = list(student.values())
print(values_list)
print(type(values_list))

#dictionary -. list of items (tuples o key-values pairs)
student = {'name':'jhon', 'age':'20'}
items_list = list(student.items())
print(items_list)

# first even nembers
numbers = [1,5,7,3,4,10]
for number in numbers:
    if number %2== 0:
        print("first even number:", number)
        break
else:
    print("no even number found")

##while True:
    #user_input = input("enter 'exit' to stop: ")
    #if user_input == "exit":
        #print("logined")
        #break
    #else:
        #print("try again")

#example
for number in range(1,6):
    if number == 3:
        print("skipping number 3")
        continue
print("number:",number) 

