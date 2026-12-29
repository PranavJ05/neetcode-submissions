class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c={}
        f=[[] for i in range(len(nums)+1)]
        for val in nums:
            c[val]=1+c.get(val,0)
        for val1,val2 in c.items():
            f[val2].append(val1)
        res=[]
        for i in range(len(f)-1,0,-1):
            for n in f[i]:
                res.append(n)            
            if len(res) == k:
                return res
        