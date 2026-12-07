class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i=0
        j=len(heights)-1
        max_height=0

        while(i<j):
            max_height=max(max_height, (j-i)*min(heights[i],heights[j]))
            if heights[i]<=heights[j]:
                i+=1
                continue
            if heights[j]<=heights[i]:
                j-=1
                continue
            
        return max_height