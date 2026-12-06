nums = [1, 2, 1, 2]

def majorityElement(nums):
    ...
    element = nums[0]
    count = 0
    
    for i in range (0, len(nums)):
        if (nums[i] == element):
            count = count + 1
            
        else:
            if (count == 0):
                element = nums[i]
                
            else:
                count = count - 1
    return element           
                
print (majorityElement(nums))