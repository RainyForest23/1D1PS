# Enumerate : create tuple consists index and value (index, value)
# but need to "unpacking" When you want to use each data seperately.

# tuple : read only, store data read only

# Why? : It makes iteration like 'for loop' shorten. Also It can take both index and value together

# for index in range(len(fruits)):
#     fruit = fruits[i]
#     print(index, fruit)

# fruits = ["apple", "banana", "cherry"]
# for i, fruit in enumerate(fruits):
#     print(i, fruit)
# 0 apple
# 1 banana
# 2 cherry

"""
NOTE
- Since given list is contiunous intiger starts from zero, We can use enumerate to use index start from 0
- so first, sort the given list, and compare with its index using 'enumerate'
- ISSUE-1 : when it comes to [0,1], how can we solve it?

"""


# class Solution:
#     def missingNumber(self, nums: list[int]) -> int:
#         # for i, num in enumerate(sort(nums)): ERROR! .sort() vs sorted()
#         nums.sort()
#         if len(nums) != nums[-1]:
#             return nums[-1]+1
#         # ISSUE-1 : solve it as edge case

#         for i, num in enumerate(nums):
#             if i != num: # [00 11 23]
#                 return i

# This is quite slow cuz "sort" of python is nlogn

# Then to optimze this, How can we use no sort function?
# Using Sum?

"""
NOTE2
- Finding Missing Number? 
- Let's use SUM
- Since We calculate all numbers within some range, just simply substract whole sum of given list of value could be a solution
"""

class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        # DEBUGGING NOTE: "range()" does not include the last one!!
        # print(range(len(nums)))
        # print(sum(range(len(nums)+1)), sum(nums))
        return sum(range(len(nums)+1))-sum(nums)


# len() = O(1)