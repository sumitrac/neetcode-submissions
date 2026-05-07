class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_count = {}

        if len(s) != len(t):
            return False 

# bascially create a hashmap of key:value pairs of char_count of s string
        for i in s:
            if i in s_count:
                s_count[i] += 1
            else:
                s_count[i] = 1
        
# iterated through the t string, check if char from s string exist, if it does decrement by 1,

        for i in t:
            if i not in s_count or s_count[i] == 0:
                return False
            s_count[i] -= 1
        return True

