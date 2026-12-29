class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        #initialize our output, currsum, and hash 
        #currsum will keep track of our current sum st it serves as our key to hash
        #our hash will keep track of all the previous subarray sums and its frequency 
            #intialize {0:1} to keep track of empty sum 
        #iterate over array and keep track of currsum as well as our diff
        #diff allows us to see what exactly our prev subarray must euqal to get to k (key for hash)
        #output will just b the running sum of all the freuqeucies witb that current diff sum 
        #we then add that specific curr sum to the hash

        output = 0
        currsum = 0 
        prevsum = {0:1}

        for val in nums:
            currsum += val 
            diff = currsum - k

            output += prevsum.get(diff, 0)
            if currsum not in prevsum:
                prevsum[currsum] = 0
            prevsum[currsum] += 1
        
        return output
