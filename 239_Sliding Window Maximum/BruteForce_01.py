nums = [9,11]
k = 2

def maxSlidingWindow(nums, k):
    ...
    n = len(nums)
    ans = []

    if (k == 1):
        return nums 
    
    for i in range (0,n-k+1):
        temp = nums[i]
        for j in range (i,i+k):
            temp = max(temp, nums[j])
        ans.append(temp)
    
            

    return ans

print (maxSlidingWindow(nums, k))