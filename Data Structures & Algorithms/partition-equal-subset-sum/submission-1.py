class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        half = total//2
        if total % 2 == 1:
            return False

        cache = {}

        

        def dfs(i,total):
            if total == half:
                return True
            if i == len(nums) or total > half:
                return False

            if (i,total) in cache:
                return cache[(i,total)]

            cache[(i,total)] = dfs(i+1,total+nums[i]) or  dfs(i+1,total)
            return cache[(i,total)]

       
            


        #find subset taht equals half
        return dfs(0,0)