class Solution(object):
    def runningSum(self, nums):
        lis=[]
        sum=0
        for i in nums:
            sum+=i
            lis.append(sum)
        return lis

        