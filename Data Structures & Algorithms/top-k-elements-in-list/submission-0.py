class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res_dict = defaultdict(int)
        temp_list = list(set(nums))
        res_list = []
        for value in temp_list:
            _count = nums.count(value)
            res_dict[value] = _count
        
        for i in range(k):
            MAX_VALUE = max(res_dict.values())
            KEY = [key for key, item in res_dict.items() if item == MAX_VALUE][0]
            res_list.append(KEY)
            res_dict.pop(KEY)
        return res_list
