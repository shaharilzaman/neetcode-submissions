class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #create a set of nums 
        #then iterate throuhg the nums in set:
        #see if nums is a vlaid starter (nums - 1) doesnt exist
            #if it doesnt exist we cna iterate while nums + length in set
        #after that specfic round we just do max of global length vs curr length

        seen = set(nums)
        output = 0
        for num in seen:
            currlen = 0
            if (num - 1) not in seen:
                while (num + currlen) in seen:
                    currlen += 1
            output = max(currlen, output)

        return output