class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        out = []
        n = len(nums)
        nums.sort()
        print(nums)
        for i, a in enumerate(nums):
            if a > 0: 
                # case where all values are positive
                break

            if i > 0 and a == nums[i - 1]:
                # skip duplicate i values
                continue

            l = i + 1
            r = n - 1
            while l < r:
                value = a + nums[l] + nums[r]
                candidate = [a, nums[l], nums[r]]
                if value > 0:
                    r -= 1
                elif value < 0:
                    l += 1
                else:
                    out.append(candidate)
                    l += 1
                    r -= 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
                
        return out
                    