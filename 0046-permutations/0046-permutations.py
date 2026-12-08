class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result=[]

        def perm(arr,start=0):
            if start==len(arr):
                result.append(arr.copy())
                return

            for i in range(start,len(arr)):
                temp=arr[start]
                arr[start]=arr[i]
                arr[i]=temp

                perm(arr, start+1)

                temp=arr[start]
                arr[start]=arr[i]
                arr[i]=temp
        perm(nums)
        return result
        