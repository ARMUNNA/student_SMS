arr = [10, 20, 30, 40, 50]

search = int(input("Enter the number to search: "))

found = False

for i in range(len(arr)):
    if arr[i] == search:
        print("Element found at index:", i)
        found = True
        break

if found == False:
    print("Element not found")