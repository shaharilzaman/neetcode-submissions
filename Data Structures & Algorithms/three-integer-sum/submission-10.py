class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # we want to sort array so we cna fix our starting point adn then essntialy run two sum
        # sort array and then enumerate 
        # for each elemnt in array we want to runa. two pointer intializing l = i + 1 and r = end
        # while l < r we want to check three cond
            # if our threesum too big, move r since we are sorted
            # if threesum too small, move l 
            # if = 0, then append 
                # but also we want to make srue we dont start l on the same number as before 
                # so while l < r and prev l == l keep moving until new l val 
                    # (we only have to do l or r since changing one side still holds unique cond)
        
        output = [] 
        nums.sort()

        for idx, val in enumerate(nums):
            if idx > 0 and val == nums[idx - 1]: # finds unique starting val
                continue
            l = idx + 1 
            r = len(nums) - 1

            while l < r:
                threeSum = val + nums[l] + nums[r]
                if threeSum < 0:
                    l += 1
                elif threeSum > 0:
                    r -= 1
                
                elif threeSum == 0:
                    output.append([val,nums[l], nums[r]])
                    l+=1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
        return output