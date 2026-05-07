class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # questions
        # - can there be more than one pairs sums?
        # - can there be depulicate integers?
        # - is there empty array?

        # Steps:
        # - create an empty hash to store int as key and index int as value
        # - iterate through the array
        # - find dif of target - int, when I find the int that sums to target, return it's indices 

        num_index = {}

        for i, num in enumerate(nums):
            complement = target - num
            if complement in num_index:
                return [num_index[complement], i]
            num_index[num] = i
        


        