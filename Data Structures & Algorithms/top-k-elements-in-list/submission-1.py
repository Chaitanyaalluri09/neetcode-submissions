class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets=defaultdict(list)
        frequency={}
        output=[]
        for i in nums:
            frequency[i]=frequency.get(i,0)+1
        for j in frequency:
            buckets[frequency[j]].append(j)
     
        for z in range(len(nums),-1,-1):
            if z in buckets:
                for n in buckets[z]:
                    output.append(n)
                    if len(output)==k:
                        return output
                
     

            
