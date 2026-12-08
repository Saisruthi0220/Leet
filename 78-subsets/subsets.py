class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res=[] #hold subsequences
        def generate(current,index):
            if index==len(nums):
                res.append(current.copy())
                return
            current.append(nums[index])
            generate(current,index+1)#Pick branch
            current.pop() #undo-backtrack
            generate(current,index+1) #Not pick branch
        generate([],0)
        return res