class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [1] * len(nums)

        # dp[i] = length of the longest increasing sequence that ends at index i
        # compute dp[i], we need to check if every previous index j<i. If nums[j] < nums[i], then we can
        # add to sequence
        for i in range(1, len(nums)):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j]+1)
        return max(dp)
        