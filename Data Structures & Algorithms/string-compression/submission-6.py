class Solution:
    def compress(self, chars: List[str]) -> int:
        comp = ""
        count = 1 
        for i in range(len(chars) - 1):
            if chars[i] == chars[i+1]:
                count += 1
            else:
                comp += chars[i] + (str(count) if count > 1 else "")
                count = 1
        comp += chars[-1] + (str(count) if count > 1 else "")# chars[-1] works even when len == 1

        chars[:len(comp)] = list(comp)             # write the result back into chars
        return len(comp)