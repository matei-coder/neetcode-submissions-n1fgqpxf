class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        temp = [0] * len(nums)

        self.mergeSort(nums, 0, len(nums) - 1, temp)

        return nums

    def mergeSort(self, nums: list[int], l: int, r: int,
                  temp: list[int]) -> None:

        if l >= r:
            return

        m = (l + r) // 2

        self.mergeSort(nums, l, m, temp)
        self.mergeSort(nums, m + 1, r, temp)

        self.merge(nums, l, m, r, temp)

    def merge(self, nums: list[int], l: int, m: int,
              r: int, temp: list[int]) -> None:

        i = l
        j = m + 1
        k = l

        while i <= m and j <= r:
            if nums[i] <= nums[j]:
                temp[k] = nums[i]
                i += 1
            else:
                temp[k] = nums[j]
                j += 1

            k += 1

        while i <= m:
            temp[k] = nums[i]
            i += 1
            k += 1

        while j <= r:
            temp[k] = nums[j]
            j += 1
            k += 1

        for i in range(l, r + 1):
            nums[i] = temp[i]