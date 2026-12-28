class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        #create two poitners l,r boths tart at zero
        #check if L is on a 0, and make sure r is one head 
        #so whole l is on a 0, keep moving r until you get to first non 0
        #swap the items at L and R and then move L and R forward

        l = 0  
        r = 0 

        while r < len(nums):
            if nums[r] != 0:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
            r += 1