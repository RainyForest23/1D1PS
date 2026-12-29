"""
NOTE
- to avoid duplicate, use set
- need to compare lenght of range. In this problem, range is started from 1 to n, so whole lenght is n.
- using sort(nlogn) function can be easy way but I want to think more about complexity.
- create a list of range 1 to n then compare it with given set
"""

# class Solution:
#     def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
#         ans = []
        
#         # compr_list= range(1,len(nums)+1) # This can handle an edge case (example 2)
#         # print(compr_list) # It print just object of range, not a form of list
#         (XXXXX) compr_list=list(range(1,len(nums)+1)) # So have to wrap up range object with list()
#         # NOTE : but does not need to wrap the range() with list(). when it comes to for loop it serve as same as typical range.
#         nums_set = list(set(nums)) # {1,2,3,4,7,8} set is kinda Dict
#         # NOTE : This code provoke ERROR
#         # print(nums_set)
#         # print(compr_list)
#         # for num in nums_set: This make condition always true. because nums_set is always included by compr_list
#         for num in compr_list:
#             # print(num)
#             if num not in nums_set:
#                 ans.append(num)
#                 # print(ans)
#         return ans

# However, This code generate "Time Limit Exceeded Error"
# Why?
# Since I use list(set(nums)), this occur O(n) due to list (set takes O(1) since it is hash)
# when find sth using "if _ in **" it takes O(n) times.
# So It is same as O(n^2) and this makes Time Limit Exceed

class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        ans = []
        cmpr= range(1,len(nums)+1)
        nums_set=set(nums)
        for num in cmpr:
            if num not in nums_set:
                ans.append(num)
        return ans