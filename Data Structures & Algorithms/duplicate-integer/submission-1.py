class Solution:
    def hasDuplicate(self, nums: List[int]): 

        # edge case
        # is there an empty array? if so what do we return on that?

        # First iterate through the array
        # create a hash table to store key as integer and count of integer as value - key:value pairs 
        # and any time I find count of integer more than 1, return True 
        
        num_count = {}

        if nums == []:
            return False

        for num in nums:
            if num in num_count:
                return True 
            else:
                num_count[num] = 1
        return False 

    # Time is O(N) because in worse case we are iterating through all integers in an array
    # Space is O(N) because we are creating hash to store key:value 






     










        # for num in nums:
        #     if num in num_count:
        #         # print(f"num")
        #         return True 
        #     else: 
        #         num_count[num] = 1
        # return False 
        
         