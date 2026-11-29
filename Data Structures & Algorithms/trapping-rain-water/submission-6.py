class Solution:
    def trap(self, height: List[int]) -> int:

        left = 0
        right = len(height) - 1
        leftMax = height[0]
        rightMax = height[-1]
        count = 0

        while left < right:
            if leftMax < rightMax:
                left += 1
                leftMax = max(leftMax, height[left])
                count += abs(leftMax - height[left])
            else:
                right -= 1
                rightMax = max(rightMax, height[right])
                count += abs(rightMax - height[right])
        return count
