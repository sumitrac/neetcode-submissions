class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # so basically adding same list of integers to the list
        # given the nums and return same nums together
        
        # return nums + nums 
        # O(2N) -> O(N)


        newList = []

        for _ in range(2): #learn something new today
            for i in nums:
                newList.append(i)
        return newList
        # newList = []
        # for i in nums:
        #     newList.append(i) * 2
        # return newList
        