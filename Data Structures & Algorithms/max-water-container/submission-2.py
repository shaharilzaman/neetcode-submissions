class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #l = 0 r = end of array
        #iterate while l < r 
        #per each movement move the smaller side (if tie move right)
        #per each voemnt calc are by getting dist from l to r * min(l,r)

        l = 0 
        r = len(heights) - 1
        area = 0
        while l != r:
            currarea = (r - l) * min(heights[l], heights[r])
            area = max(area,currarea)
            if heights[l] < heights[r]:
                l+=1
            else:
                r -= 1
        return area

