#DP(1D)-> Find max no. of ways we can find
# Time Complexity : O(m*n)  #coins[]*amount
# Space Complexity : o(n) #1D amount array
# Did this code successfully run on Leetcode :Yes 


#Intutuion
# We build 12d array where dp[j] tells min coins req to make 'j' 
#case0-If we can't pick the current coin, we just use the value from the row above.
#case1-Else we take the min between skipping it and picking it (which also adds 1 coin).

class Solution:
    def change(self, amount: int, coins: list[int]) -> int:

        m=len(coins)
        n=amount
        #Intialize array
        dp=[0]*(n+1) ##with no we cant make 0
        dp[0]=1 #with no coins we can make 0
        
        #iterate and fill table from col-0 to n+1, row 1 to m+1
        for r in range(1,m+1):
            for c in range(n+1):
                #if amount<denom-> only case0
                if coins[r-1]<=c:
                    #dp[c]=dp[c]
                #else case0+case1 
                #else:
                    dp[c]=dp[c]+dp[c-coins[r-1]]

        return dp[n]

#DP(2D)
# Time Complexity : O(m*n)  #coins[]*amount
# Space Complexity : o(m*n) #2d array
# Did this code successfully run on Leetcode :Yes 


#Intutuion
# We build a 2d array where dp[i][j] tells min coins req to make 'j' using first 'i' coins
#case0-If we can't pick the current coin, we just use the value from the row above.
#case1-Else we take the min between skipping it and picking it (which also adds 1 coin).
class Solution:
    def change(self, amount: int, coins: list[int]) -> int:

        m=len(coins)
        n=amount
        #Intialize array
        dp=[[0 for _ in range(n+1)] for _ in range(m+1)]
        dp[0][0]=1 #with no or any coins we cant make 0

        for i in range(1,m+1):
            dp[i][0]=1  #[0]^ amount ->with no coins we cant make any amount
        
        #iterate and fill table from col-0 to n+1, row 1 to m+1
        for r in range(1,m+1):
            for c in range(n+1):
                #if amount<denom-> only case0
                if c<coins[r-1]:
                    dp[r][c]=dp[r-1][c]
                #else case0+case1 
                else:
                    dp[r][c]=dp[r-1][c]+dp[r][c-coins[r-1]]

        return dp[m][n]

        



#Exhaustive approach
# Time Complexity : O(2^(m+n))  #exponential tree
# Space Complexity : o(m+n) #size of call stack ->amount
# Did this code successfully run on Leetcode :Yes (Time limit exceeded)

#Intutuion
class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        return self.helper(amount,coins,0)
        

    def helper(self, amount, coins ,index):

        #base
        if  index==len(coins) or amount<0:
            return 0
        if amount==0:
            return 1

        #logic

        case0=self.helper(amount,coins,index+1)    
        case1=self.helper(amount-coins[index],coins,index)


        return case0+case1   
