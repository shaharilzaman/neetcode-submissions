class Solution:
    def compress(self, chars: List[str]) -> int:
        #1.almost like a two pointer, one poiner keeps track of where we are in the chars list
        #secodn pointer keeps track of where we inserted
        #iterate throuhg list and keep track of that specific group size 
        #if the group size is > 1 then we want to isnert
        #how we isnert is that from chars[i:i+insert] = list(str(group))
        #after we change the char str to be the new group we want 

        ins = 0
        i = 0
        while i < len(chars):
            group = 1 
            while (group + i) < len(chars) and chars[i] == chars[i+group]:
                group += 1
            chars[ins] = chars[i]
            ins += 1 
            if group > 1:
                string = str(group)
                chars[ins: ins + len(string)] = list(string)
                ins += len(string)
            i += group
        
        return ins