class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #create a hash val -> val + 1
        #iterate through the nums and see does the val + 1 exist in hash
        #if so then output += 1
        #if not reset beginning number to be the next number in the hash
        #and then repreat process until we iterate trhough all and return output

        next_val = {}
        for num in nums:
            next_val[num] = num + 1

        output = 0
        for num in next_val:
            # skip if num is not the start of a streak
            if num - 1 in next_val:
                continue

            currlen = 1
            next_num = next_val[num]

            # keep following the chain
            while next_num in next_val:
                currlen += 1
                next_num = next_val[next_num]

            output = max(output, currlen)

        return output