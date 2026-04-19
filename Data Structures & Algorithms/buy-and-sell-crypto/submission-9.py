class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        max_ = 0

        buy_ptr,sell_ptr = 0 , 1

        while sell_ptr < len(prices):

            if prices[buy_ptr] <= prices[sell_ptr]:
                profit = abs(prices[buy_ptr] - prices[sell_ptr])
                max_ = max(max_, profit)
                
                sell_ptr += 1
            elif prices[buy_ptr] > prices[sell_ptr]:
                buy_ptr += 1
            else:
                sell_ptr += 1
                buy_ptr += 1
                

        return max_