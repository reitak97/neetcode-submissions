class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = max(nums)
        curMax = 1
        curMin = 1
        for n in nums:
          
            
            temp = curMin
            curMin = min(n,n*curMin,n*curMax)
            curMax = max(n,n*temp,n*curMax)

            res = max(res,curMax)

        return res