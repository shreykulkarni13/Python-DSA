nums1 = [-1,0,0,3,3,3,0,0,0]
m = 6
nums2 = [1,2,2]
n = 3
 
def merge(nums1, m, nums2, n):
    ...
    i = 0
    
    while (nums1[i] != 0):
        i = i + 1
    
    for j in range (0,n):
        nums1[i+j] = nums2[j]
        
    nums1.sort()
    return nums1

print(merge(nums1,m,nums2,n))