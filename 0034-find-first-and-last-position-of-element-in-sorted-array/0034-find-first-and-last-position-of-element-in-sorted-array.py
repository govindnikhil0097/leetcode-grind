class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def find(isFirst):
            ans = -1
            l, r = 0, len(nums) - 1
            while l <= r:
                mid = (l + r)//2
                if nums[mid] < target:
                    l = mid + 1
                elif nums[mid] > target:
                    r = mid - 1
                else:
                    ans = mid
                    if isFirst:
                        r = mid - 1
                    else:
                        l = mid + 1
            return ans
        return [find(True), find(False)]
        
