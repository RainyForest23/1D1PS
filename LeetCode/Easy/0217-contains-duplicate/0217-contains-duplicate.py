# To make Nested loop(중첩 루프) can be solution
# [1,2,3,1] <- outer loop
# [1,2,3,1] <- inner loop
# then compare each value
# but this would be not a best solution. (On^2)

# class Solution_Nested:
#     def containsDuplicate(self, nums: list[int]) -> bool:
#         for i in range(len(nums)): # range(len([1,2,3,1])) => (0~3)
#             for j in range(i+1, len(nums)):
#                 if nums[i] == nums[j]:
#                     return True        
#         return False


# To make better solution, let's using Sets.
# Sets: special form of Dict. It gathers only keys of Dictionary. Since key of Dict cannot be duplicated, So It ensure data to have no duplication.
# Due to this characteristic of Set, We just create a set of given list and then compare their length together.

class Solution:
    def containsDuplicate(self, nums) -> bool:
        # compared_set = len(set(nums))
        if len(set(nums)) != len(nums):
            return True
        return False


        