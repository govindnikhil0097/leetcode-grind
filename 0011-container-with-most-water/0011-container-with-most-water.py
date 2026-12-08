class Solution:
    def maxArea(self, height: list[int]) -> int:
        low, high = 0, len(height) - 1
        maxArea = 0
        while low < high:
            width = high - low
            ht = min(height[low], height[high])
            area = width * ht
            maxArea = max(area, maxArea)

            if height[low] < height[high]:
                low += 1
            else:
                high -= 1
        return maxArea