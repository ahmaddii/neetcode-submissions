class Solution:
    def maxArea(self, heights: List[int]) -> int:

# time complexity is 0(n)
        res = 0
        l,r = 0,len(heights) - 1

        while l < r:
            area = (r-l) * min(heights[l],heights[r])
            res = max(res,area)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return res

# Brute Force with 0(n"2)
        # res = 0

        # for L in range(len(heights)):
        #     for R in range(L+1,len(heights)):
        #         area = (R-L) * min(heights[L],heights[R])
        #         res = max(res,area)
        # return res
        