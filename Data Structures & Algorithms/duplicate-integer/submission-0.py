class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # nums = [1,2,3,4]
        # print(nums)
        return len(nums) != len(set(nums))