class Solution:
    def candy(self, ratings: List[int]) -> int:
        n = len(ratings)
        candies = [1] * n

        # Left pass: respect left neighbors
        for l in range(1, n):
            if ratings[l] > ratings[l - 1]:
                candies[l] = candies[l - 1] + 1
        

        # Right pass: respect right neighbors without breaking left pass
        for r in range(n - 2, -1, -1):
            if ratings[r] > ratings[r + 1]:
                candies[r] = max(candies[r], candies[r + 1] + 1)
    
        return sum(candies)