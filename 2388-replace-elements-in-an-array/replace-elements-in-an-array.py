class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:

        dict_nums = {value: index for index, value in enumerate(nums)}

        for i, j in operations:
            index = dict_nums.pop(i)
            dict_nums[j] = index
            nums[index] = j

        return nums