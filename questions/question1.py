# LeetCode 198: House Robber.
# Stickler the thief (person)
#  wants to loot money from the houses arranged in a line. (so we use an array)

#   He cannot loot two consecutive houses and aims to maximize his total loot. (loot maxing)

# Given an array, arr[] where arr[i] represents the amount of money in the i-th house. Find the maximum amount he can loot.

# function(lootmaxing(arr[i]):    {
# if(x=2, skip) else
#  add+1
# }
# return max_loot

#interviews notes, we want to loot every odd house or every even house, but not both. We can use dynamic programming to solve this problem efficiently.

def maxLootRec(arr, n):
    
    # If no houses are left, return 0.
    if n <= 0:
        return 0
  
    # If only 1 house is left, rob it. 
    if n == 1:
        return arr[0]

    # Two Choices: Rob the nth house and do not rob the nth house 
    pick = arr[n - 1] + maxLootRec(arr, n - 2)
    notPick = maxLootRec(arr, n - 1)

    # Return the max of two choices
    return max(pick, notPick)

# Function to calculate the maximum stolen value
def findMaxSum(arr):
    n = len(arr)
  
    # Call the recursive function for n houses
    return maxLootRec(arr, n)

if __name__ == "__main__":
    arr = [6, 5, 5, 7, 4]
    print(findMaxSum(arr))

# output:
# 15

# [Done] exited with code=0 in 0.071 seconds