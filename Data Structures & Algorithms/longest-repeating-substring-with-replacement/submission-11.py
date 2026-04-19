class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        counts = {}

        res = 0

        l, r = 0, 0

        window_size = 0

        while r < len(s):

            window_size += 1

            if s[r] not in counts:
                counts[s[r]] = 1
            else:
                counts[s[r]] += 1

            max_key = max(counts, key=counts.get)
            max_value = max(counts.values())

            length = window_size - max_value

            if length > k:
                
                counts[s[l]] -= 1
                l += 1
                window_size -= 1
            
            r += 1
            
            res = max(res, window_size)
        return res



            




            

