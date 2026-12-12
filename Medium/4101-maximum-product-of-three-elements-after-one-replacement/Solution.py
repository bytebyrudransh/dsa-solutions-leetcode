class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        high = max(nums)
        low = min(nums)
        if high >= -low:
            big = high
            nums.remove(high)
        else:
            big = -low
            nums.remove(low)
        second = max(max(nums), -min(nums))
        return big * second * 100000