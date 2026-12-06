class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        best = 0
        for right in range(1,len(prices)):
            if prices[right] > prices[left]:
                diff = prices[right] - prices[left]
                if diff > best:
                    best = diff
            else:
                left = right
        return best 