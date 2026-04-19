class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        s = set(nums)
        longest = 0

        for n in s:
            length = 1
            if (n - 1) not in s:
                while (n + length) in s:
                    length += 1
            longest = max(length, longest)
        return longest
                
        