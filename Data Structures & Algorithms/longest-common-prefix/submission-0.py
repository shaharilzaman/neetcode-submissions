class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        #sort our str by character length 
        #use the shrotest word as our key that we will check all the otehr words against
        #we check does the entire shortests word exist within the next word
            #while loop
            #if so then keep using that shrotest word as our key
            #if not then shorted the key by one character and check again
        #after we have a viable key we repreat against the other words 

        sorted_strs = sorted(strs, key=len)
        key = sorted_strs[0]

        for word in sorted_strs[1:]:
            while key:
                if key == word[:len(key)]:
                    break
                key = key[:len(key) - 1]
        return key

