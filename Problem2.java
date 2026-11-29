// Time Complexity: O(n * m), where n is the number of coins and m is the target amount.
// Space Complexity: O(m), as a 1D DP array is used.

// Approach: Create a DP array where dp[i] represents the number of ways to make amount i, and initialize dp[0] to 1 as there is one way to make zero amount.
// For each coin, iterate from its value to the target amount and update dp[i] by adding dp[i - coin] to the existing number of combinations.
// Iterating over coins first avoids counting different arrangements of the same combination, and return dp[amount] at the end.

// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No
class Solution {
    public int change(int amount, int[] coins) {
        int[] dp = new int[amount+1];
        dp[0] = 1;
        for(int coin : coins){
            for(int i=coin;i<=amount;i++){
                dp[i] = dp[i] +dp[i-coin];
            }
        }
        return dp[amount];
    }
}
