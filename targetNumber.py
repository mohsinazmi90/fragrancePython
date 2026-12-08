nums = [2, 5, 2, 1, 3, 4]
target = 6

def target_number(nums, target):
    added = 0
    for num in range(len(nums)):
        for rest in range(num + 1, len(nums)): 
            added = nums[num] + nums[rest]
            if added == target:
                return[num, rest]
            
print(target_number(nums, target))