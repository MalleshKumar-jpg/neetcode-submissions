class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l=0
        r=len(heights)-1

        max_area = 0

        while(l<r):
            max_area = max(max_area, (r-l)*min(heights[l],heights[r]))

            if(heights[l]<=heights[r]):
                l+=1
                continue

            if(heights[r]<=heights[l]):
                r-=1
                continue

        return max_area