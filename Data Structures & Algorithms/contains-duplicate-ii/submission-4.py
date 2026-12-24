class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:

        l = 0
        elements = set()
        n = len(nums)

        while l < n:
            
            if nums[l] not in elements:
                elements.add(nums[l])
            else:
                return True

            if l >= k:
                elements.remove(nums[l-k])


            l+=1

        return False
        
        



        