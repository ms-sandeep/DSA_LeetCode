class Solution(object):
    def letterCasePermutation(self, s, index=0):
        res=[]

        def solve(arr,index):
            if len(s)==index:
                res.append(arr)
                return

            ch=s[index]
            if ch.isdigit():
                solve(arr+ch,index+1)
            else:
                solve(arr+ch.lower(),index+1)

                solve(arr+ch.upper(), index+1)

        solve("",0)
        return res



        
        