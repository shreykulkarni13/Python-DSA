nums = [1,3,2,1]    
def getConcatenation(nums):
    ...
    n = len(nums)
    
    for i in range (0,n):
        nums.append(nums[i])
        
    return nums

print (getConcatenation(nums))