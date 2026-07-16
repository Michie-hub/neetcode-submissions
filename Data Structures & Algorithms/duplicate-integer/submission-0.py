class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for r in range(len(nums)):
            for s in range(r + 1, len(nums)):
                if nums[r] == nums[s]:
                    return True
        return False
            
            
        