class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        postfix = 1
        prefix = 1
        res = nums[0]
        n = len(nums)
        for i in range(len(nums)):

            prefix = nums[i] * (prefix or 1)
            postfix = nums[n-i-1] * (postfix or 1)

            res = max(res,prefix,postfix)
        return res