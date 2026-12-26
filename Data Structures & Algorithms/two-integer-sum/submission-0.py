class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #iterate throuhg array to create a hash st number ib array (key) -> index
        #iterate over the keys and see does that specific value of that key exist as a diff key

        diffmap = {}
        for idx, val in enumerate(nums):
            diffmap[val] = idx

        for idx, val in enumerate(nums):
            diff = target - val
            if diff in diffmap and diffmap[diff] != idx:
                return [idx, diffmap[diff]]
        return []