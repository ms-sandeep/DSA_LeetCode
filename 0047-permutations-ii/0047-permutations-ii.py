class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        result=[]

        def solve(arr, start):
            if len(arr)==start:
                if arr not in result:
                    result.append(arr.copy())

                    return
            
            for i in range(start,len(arr)):
                temp =arr[start]
                arr[start]=arr[i]
                arr[i]=temp

                solve(arr, start+1)

                temp=arr[start]
                arr[start]=arr[i]
                arr[i]=temp
        solve(nums,0)
        return result

        