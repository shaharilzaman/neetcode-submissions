class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #iterate throuhg array to create a hash st number ib array (key) -> index
        #iterate over the keys and see does that specific value of that key exist as a diff key

        seen = {}  # value -> index

        for idx, val in enumerate(nums):
            diff = target - val
            if diff in seen:
                return [seen[diff], idx]
            seen[val] = idx

        return []