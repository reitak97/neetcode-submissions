class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        cache = {}
      

        def dfs(total):
            if total == amount:
                return 0
            
            if total > amount:
                return amount +1

            if total in cache:
                return cache[total]
            res = amount +1
            for c in coins:
              
                    
                res = min(res, 1 + dfs(total +c))
            cache[total] = res
            return res
        
        res = dfs(0)
        return -1 if res == amount +1 else res