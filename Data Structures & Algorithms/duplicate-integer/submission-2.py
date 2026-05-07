class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        # Questions:
        # Can there be empty input? What do we return for empty input?
        # does it make a difference that there is more than 1 duplicates?
        
        
        # Start up with creating an empty hash map to store key:value pairs -> key as integer and value as the count of integer
        
        int_count = {}

        for i in nums:
            if i in int_count:
                int_count[i] += 1
            else:
                int_count[i] = 1

        for i in int_count:
            if int_count[i] > 1:
                return True 
        return False 
            
