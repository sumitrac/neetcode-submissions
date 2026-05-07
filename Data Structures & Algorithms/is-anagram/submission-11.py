class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # Anagram - string that contains the exact same characters as another string
        
        # Questions/assumations
        # is also same length? 
        # is lower and upper case letter consider same? 
            # contastraints - both arrays consist of lowercase English letters 
        # What should we return we empty arrays?

        # Edge cases
        # return None with empty arrays

        # # Algorithm 
        # - iterate through array S 
        # - create an empty hash table to store letter as key and count of int as value for array S
        # - also iterate through array T and deduct the count of letter as we find the same letter
        # - if the counts of letter(which is value is zero, then we return True else return False)

# input: s = "car" t "tar"

        

        char_count = {} 

        if len(s) != len(t):
            return False 

        for char in s:
            if char in char_count:
                char_count[char] += 1
            else:
                char_count[char] = 1

        for char in t:
            if char not in char_count or char_count[char] == 0:
                return False 
            char_count[char] -= 1
        return True

    # Time - O(N)
    # Space - O(N)

        