# Time Complexity : O(n*m) whewre m is the amount and n is the len of the array
# Space Complexity : O(m)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. We initiate the dp array with all 0 except for index 0, since there are 1 way to make 0 using 0 and no way to make higher amounts with 0
#          2. We loop through the coin in coins and the dp array. At each step/cell, we either take or leave the current denomination, skipping the current coin has already been calculated and is already at the current index of dp, choosing the current coin, creates a scenario which is at current index minus the denoination.
#          3. By the end of the loop, the final combo sum will be at the last index of the dp array.

class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        dp = [0] * (amount + 1)
        dp[0] = 1

        for coin in coins:
            for j in range(coin, amount + 1):
                dp[j] = dp[j] + dp[j-coin]
        return dp[amount]