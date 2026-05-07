class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # find anagram 
        # group them and return 

        # edge cases /assumation 
            # What do we return when there is no anagram - return given input
            # Return empty array - with empty array input 
            # all letters are lowercase 

        # steps
        # - create an empty defaultdict of list to store anagrams 
        # - iterate through the word in strs
        # - intialize char_count (list of 26) to count the frequency for char
        # - iterate through each char in the word and update the count of char
        # - convert char_count to tuple to use as key
        # - return the list of anagrams 

        anagramList = defaultdict(list)

        for word in strs:
            char_count = [0] * 26

            for char in word:
                char_count[ord(char) - ord('a')] += 1

            key = tuple(char_count) 
            anagramList[key].append(word)

        return list(anagramList.values())

        # Time is O(NK) because are are iterating through each word and char 
        # Space is O(NK) because there are multiple words we store



        

        