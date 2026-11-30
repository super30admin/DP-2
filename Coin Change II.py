#Problem 2
#Using Bottoms Up approach using Dynamic programming.
#T: O(m*n)
#S: O(n)
#where m is the length of the array coins and n is the amount.


class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        dp = [0] * (amount+1)
        dp[0] = 1

        for coin in coins:
            for a in range(coin, amount+1):
                dp[a] = dp[a] + dp[a-coin]

        return dp[amount]