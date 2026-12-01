class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        hm = {}

        def dfs(amount):
            if amount == 0:
                return 0
            if amount in hm:
                return hm[amount]
            res = float('inf')
            for c in coins:
                if amount - c >= 0:
                    res = min(res, 1 + dfs(amount-c))
            hm[amount] = res
            return res
        ans = dfs(amount)
        return ans if ans != float('inf') else -1

