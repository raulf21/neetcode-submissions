class Solution:
    def minNumberOperations(self, target: List[int]) -> int:
        """Return the minimum subarray increments to build `target` from zeros.

        Greedy invariant: sweeping left to right, each element can reuse all
        increments performed for its left neighbor. New operations are only
        needed when `target[i]` exceeds `target[i - 1]`.

        Time: O(n) | Space: O(1)
        """
        # base cost to build the first element from 0
        res = target[0]
        for i in range(1, len(target)):
            # if target[i] < target[i-1], its increment already covered
            # by extending the previous element's subarray; otherwise pay the rise 
            res += max(target[i]- target[i-1], 0)
        return res
        