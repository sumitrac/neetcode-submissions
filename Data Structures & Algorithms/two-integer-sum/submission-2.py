class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # what's the return for empty array?
        # is array sorted?
        # steps
        # iterate through the array, assign key:value pairs with num_count on hashmap
        # check if diff of target exist, return their indices 

        num_count = {}

        for i, num in enumerate(nums):
            diff = target - num

            if diff in num_count:
                return [num_count[diff], i]
            else:
                num_count[num] = i

        



        