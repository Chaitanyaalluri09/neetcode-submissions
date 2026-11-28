class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap={}
        for i in range(len(nums)):
            look=target-nums[i]
            if look in hashmap:
                return list((hashmap[look],i))
            hashmap[nums[i]]=i