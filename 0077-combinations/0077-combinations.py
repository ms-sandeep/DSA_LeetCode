class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        res=[]

        def solve(arr, index):
            if len(arr)==k:
                res.append(arr)
                return

            for i in range(index,n+1):
                solve(arr+[i],i+1)

        solve([],1)
        return res
        