class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        right = [0] * n
        left = [0] * n
        ans = [0] * n

        left[n-1] = nums[n-1]
        right[0] = nums[0]

        for i in range(1 , n):
            right[i] = right[i-1] * nums[i]
        
        for i in range(n-2 , -1 , -1):
            left[i] = left[i+1] * nums[i]

        for i in range(n):
            #print (f"{left[i]} {right[i]}")
            l = left[i+1] if i<n-1 else 1
            r = right[i-1] if i>0 else 1

            ans[i] = l *r

        return ans
        