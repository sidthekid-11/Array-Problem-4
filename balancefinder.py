#PART - 1: Slices and their sums

arr = [-3,5,3,1,1,0,0]
print("Original Array: ",arr)
print("Left of index 2:",arr[:2])
print("Right of index 2:",arr[3:])
print("Sum of Left index:",sum(arr[:2]))
print("Sum of Right index:",sum(arr[3:]))
print()

#PART - 2: Balance at every index
for i in range(len(arr)):
    L = sum(arr[:i])
    R = sum(arr[i + 1:])
    print("Index",i,"-> Left:",L,"Right:",R)
print()

#PART - 3: Equilibrium Point
for i in range(len(arr)):
    if sum(arr[:i]) == sum(arr[i + 1:]):
        print("Index",i,"Element",arr[i])
        print()
#PART - 4: Growing subarray
nums = [1,0,3,-5,3,-4,2,4,1,1,9,7]
target = 6
print(nums)
curr = 0
for i in range(len(nums)):
    curr += nums[i]
    print("Currrent value is:",curr)
    if curr >= target:
        break
print()

#PART - 5:Finding Subarray with Target sum
print("Searching all windows:")
f = False
for i in range(len(nums)):
    if f:
        break
    curr = 0
    for j in range(len(nums)):
        curr += nums[j]
        if curr == target:
            print("Found",j)
            f = True
            break
        if curr > target:
            True
if not f:
    print("Nothing was Found!")