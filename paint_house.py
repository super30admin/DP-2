# Time Complexity : O(n)  #houses
# Space Complexity : o(1) #no of house* colors 2D
# Did this code successfully run on Leetcode :Yes 

#intution- DP()
#We work backwards from the last 3 house in 3 variables
#For each house->we update the color costs based on the min of the other two from the next house.
#after iteration done, we return the minimum among the 1st row three updated values.

def paint_house(costs: list[list[int]]) -> int:
    if costs==None or len(costs)==0:
        return 0
    n=len(costs)

    for i in range(n-2,-1,-1):
        costs[i][0]=costs[i][0]+min(costs[i+1][1],costs[i+1][2])
        costs[i][1]=costs[i][1]+min(costs[i+1][0],costs[i+1][2])
        costs[i][2]=costs[i][2]+min(costs[i+1][1],costs[i+1][0])

    return min(costs[0][0],costs[0][1],costs[0][2])



# Time Complexity : O(n)  #houses
# Space Complexity : o(3n) #no of house* colors 2D
# Did this code successfully run on Leetcode :Yes 

#intution- DP(Tabulation)
def paint_house(costs: list[list[int]]) -> int:
    if costs==None or len(costs)==0:
        return 0
    n=len(costs)
    dp=[[0 for _ in range(3)] for _ in range(n)]
    dp[n-1][0]=costs[n-1][0]
    dp[n-1][1]=costs[n-1][1]
    dp[n-1][2]=costs[n-1][2]

    for i in range(n-2,-1,-1):
        dp[i][0]=costs[i][0]+min(dp[i+1][1],dp[i+1][2])
        dp[i][1]=costs[i][1]+min(dp[i+1][0],dp[i+1][2])
        dp[i][2]=costs[i][2]+min(dp[i+1][1],dp[i+1][0])

    return min(dp[0][0],dp[0][1],dp[0][2])




# Time Complexity : O(2^(m+n))  #houses*colors
# Space Complexity : o(n*m) #no of house* colors tree
# Did this code successfully run on Leetcode :Yes 

#intution- Exhaustive
#Caluclate for each color from starting
#if R is taken, then add min of next level (B,G) and respectively

def paint_house(costs: list[list[int]]) -> int:
    return min(helper(costs,0,0),helper(costs,0,1),helper(costs,0,2))


def helper(costs,index,color):
    #Base
    if index==len(costs):
        return 0

    #Logic
    
    if color==0:
        return costs[index][0]+min(helper(costs,index+1,1),helper(costs,index+1,2))

    if color==1:
        return costs[index][1]+min(helper(costs,index+1,0),helper(costs,index+1,2))

    if color==2:
        return costs[index][2]+min(helper(costs,index+1,1),helper(costs,index+1,0))
    

