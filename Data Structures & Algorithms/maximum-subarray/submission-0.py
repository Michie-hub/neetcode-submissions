class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
       maxSum = nums[0]
       curSum = 0
       n = len(nums)

       for i in range(n):
        if curSum < 0:
            curSum = 0 
        curSum += nums[i]
        maxSum = max(maxSum, curSum)
       return maxSum

        