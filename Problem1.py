# Time Complexity : O(n)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. We do a bottom up dp and start with 3 variables for each color and their starting value as the last row.
#          2. Then we iterate from second last index and calculate the cost of skipping the current color or taking it based on the data available from index + 1.
#          3. By the end, we will have 3 options to choose from and we return the min of those.

class Solution: 
    def minCost(self, costs: List[List[int]]):
        if not costs:
            return 0
        n = len(costs)

        # for i in range(len(costs) - 2, -1, -1):
        #     costs[i][0] = costs[i][0] + min(costs[i+1][1], costs[i+1][2])
        #     costs[i][1] = costs[i][1] + min(costs[i+1][0], costs[i+1][2])
        #     costs[i][2] = costs[i][2] + min(costs[i+1][0], costs[i+1][1])
        # return min(costs[0][0], min(costs[0][1], costs[0][2]))
        #Unmutated input solution:
        r, b, g = costs[-1]

        for i in range(n-2, -1, -1):
            r, b, g = (
                costs[i][0] + min(b, g),
                costs[i][1] + min(r, g),
                costs[i][2] + min(r, b)
            )
        return min(r, b, g)