#There is a row of n houses, where each house can be painted one of three colors: red, blue, or green. The cost of painting each house with a certain color is different. You have to paint all the houses such that no two adjacent houses have the same color.

# The cost of painting each house with a certain color is represented by an n x 3 cost matrix costs.

# For example, costs[0][0] is the cost of painting house 0 with the color red; costs[1][2] is the cost of painting house 1 with color green, and so on...
# Return the minimum cost to paint all houses.

#Time complexity: O(m)
#Space complexity: O(m * n)

class Solution:
    def minCost(self, costs: list[list[int]]) -> int:
        m = len(costs)
        n = len(costs[0])
        dp = [[0 for i in range(n)] for i in range(m)]
        dp[m-1][0] = costs[m-1][0]
        dp[m-1][1] = costs[m-1][1]
        dp[m-1][2] = costs[m-1][2]

        for i in range(m-2, -1, -1):
            for j in range(0, n):
                if j == 0:
                    dp[i][j] = costs[i][j] + min(dp[i+1][1], dp[i+1][2])
                elif j == 1:
                    dp[i][j] = costs[i][j] + min(dp[i+1][0], dp[i+1][2])
                else:
                    dp[i][j] = costs[i][j] + min(dp[i+1][0], dp[i+1][1])

        return min(dp[0][0], min(dp[0][1], dp[0][2]))


#other solution for saving space and reduce space complexity.

class Solution:
    def minCost(self, costs: list[list[int]]) -> int:
        m = len(costs)
        n = len(costs[0])
        dp = [0 for i in range(n)]
        dp[0] = costs[m-1][0]
        dp[1] = costs[m-1][1]
        dp[2] = costs[m-1][2]

        tempR = 0
        tempG = 0

        for i in range(m-2, -1, -1):
            for j in range(0, n):
                if j == 0:
                    tempR = dp[0]
                    tempG = dp[1]
                    dp[j] = costs[i][j] + min(dp[1], dp[2])
                elif j == 1:
                    dp[j] = costs[i][j] + min(tempR, dp[2])
                else:
                    dp[j] = costs[i][j] + min(tempR, tempG)

        print(dp)
                
                

        return min(dp[0], min(dp[1], dp[2]))