#Problem 1
#Using Memoization.
#T: O(n)

#S: O(n)


class Solution:
    def minCost(self, costs):  # 0-R, 1-B, 2-G
        n = len(costs)
        self.memo = [[0]*3 for i in range(n)]
        colorR = self.helper(costs, 0, 0)
        colorB = self.helper(costs, 0, 1)
        colorG = self.helper(costs, 0, 2)

        return min(colorR, min(colorB, colorG))

    def helper(self, costs, i, color):
        if i == len(costs):
            return 0

        if self.memo[i][color] != 0:
            return self.memo[i][color]

        result = 0

        if color == 0:
            result = min(self.helper(costs, i+1, 1) + costs[i][0],
                         self.helper(costs, i+1, 1) + costs[i][0])

        elif color == 1:
            result = min(self.helper(costs, i+1, 0) + costs[i][1],
                         self.helper(costs, i+1, 2) + costs[i][1])

        elif color == 2:
            result = min(self.helper(costs, i+1, 0) + costs[i][2],
                         self.helper(costs, i+1, 1) + costs[i][2])

        self.memo[i][color] = result
        return result
