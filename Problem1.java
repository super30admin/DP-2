// Time Complexity: O(n), where n is the number of houses.
// Space Complexity: O(1), as only a fixed number of variables are used.

// Approach: Maintain three variables to store the minimum cost of painting the previous house with each of the three colors.
// For each house, calculate the cost of painting it with a particular color by adding its painting cost to the minimum cost of the other two colors from the previous house.
// After all houses are processed, return the minimum of the three variables.

// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No

class Solution {
    public int minCost(int[][] costs) {
        int red = 0;
        int blue = 0;
        int green = 0;

        for(int i = 0; i < costs.length; i++){
            int r = costs[i][0] + Math.min(blue, green);
            int b = costs[i][1] + Math.min(red, green);
            int g = costs[i][2] + Math.min(red, blue);

            red = r;
            blue = b;
            green = g;
        }

        return Math.min(red, Math.min(blue, green));
    }
}
