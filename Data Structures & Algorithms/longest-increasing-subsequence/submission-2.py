class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        if not nums:
            return 0

        tails = []

        for num in nums:
            # if num is stictly larger than biggest tail, 
            # it extends our longest seuqnce by 1
            if not tails or num > tails[-1]:
                tails.append(num)

            else:
                # binary search for left most index 'l' where tails[l] >= num
                l, r = 0, len(tails) -1
                while l<=r:
                    mid = l+(r-l) // 2
                    if tails[mid] < num:
                        l = mid + 1 # tails[mid] is to small to replace, search right
                    else:
                        r = mid - 1
                # replaces tail[l] with num to keep ending values as small as possible 
                tails[l] = num
        return len(tails)
        