class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #intialize our buy to be the first elm and profit to be 0
        #iterate through the array of prcies ajnd see if buy - price > profit
        #at the same time we cna only change buy if the curr buy < buy 
        #do for the entire array and we return profit

        buy = prices[0]
        profit = 0

        for sell in prices[1:]:
            profit = max(profit, sell - buy)
            buy = min(buy, sell)

        return profit
