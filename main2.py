#4.b)linear search using list

inp = input("Enter elements of the list separated by spaces: ")
nums = inp.split()
numbers=[]
for num in nums:
        numbers.append(int(num))
key = int(input("Enter the element to search for: "))

flag=0
for i in range(len(numbers)):
    if numbers[i] == key:
        flag=1
        break

if flag != 0:
   print(key,"Found at position",i)
else:
   print(key," not found in the list.")