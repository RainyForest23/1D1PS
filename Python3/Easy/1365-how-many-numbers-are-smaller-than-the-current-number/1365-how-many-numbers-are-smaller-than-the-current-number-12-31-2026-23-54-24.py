# Also We can solve it using nested loop like Two Sum checking each number bigger than any other numbers
# But like any other nested solution it also quite slow, but basic and easy to think at first time.

"""
NOTE
- nested loop with conter
- mark one number in outer loop then compare it in inner loop using "if"
- if compared number in inner loop is smaller than the number of outer loop, increase the counter +=1
"""


# class Solution:
#     def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
#         ans = []
#         for i in nums:
#             ctr = 0 # initiate counter at each round
#             for j in nums:
#                 if i > j:
#                     ctr += 1
#             ans.append(ctr)
#         return ans

# Since it does not require indices, so do not need to use enumerate


# But like as we did before, Let's Find another better solution faster than nested loop
# How about using sorted(), O(nlogn)?

"""
NOTE
- When using sort function, just substract each neighbored indices would be the solution.
- So enumerate would be good about this approach
- ISSUE : But when it comes to same number, How can we handle it?
- take it as edge case?
- use hashmap to record operation
- then make list using that dictionary
"""
# temp = [1,2,2,3,8]
# indx = [0,*1*,2,3,4]
# []

# class Solution:
#     def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
#         temp = sorted(nums)
#         d = {}
#         for i, v in enumerate(temp):
#             if v not in d:
#                 d[v]=i # d = {1:0, 2:1, 3:3, 8:4}

#         ans = []
#         for v in nums:
#             ans.append(d[v])
#         return ans

# Time complexity is more important than Space. 
# Since Space is cheap so we need to more focusing on Time complexity

# Challenge
# is there O(n) or O(1) solution?
# Since this problem constraint range of input smaller than 100 so O(n) is possible time complexity
# Question
# Is it good solution? does not think about expansability only because of constraint?

# class Solution:
#     def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
#         count = [0]*101 # 0~100

#         for i in nums:
#             count[i] += 1 # make counter list (like table)
#             # 0 1 2 3 4 5 6 7 8 ... 100 101
#             # -----------------------------
#             # 0 1 2 1 0 0 0 0 1 ...  0   0
        
#         ans = []
#         for i in nums:
#             ans.append(sum(count[:i]))
#         return ans



        # list comprehension -> Make sure to get used to!!
        # return [sum(count[:x]) for x in nums]

        # squre brackets [] serve as creating list and append()
        # meaning : make list with result of operation(iterated)

        # also when we want to make dictionary of set with comprehension, 
        # just replacing squre bracket to curly {} or parentheses, parens () (퍼렌터시스)

        # like
        # {x: x * 2 for x in nums} # make dictionary represents squre of each number,


# To be short (just for visablilty )
class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        count = [0]*101 # 0~100

        for x in nums:
            count[x] += 1

        return [sum(count[:x]) for x in nums]


# Also to get used to lambda and map function,
# format : "lambda input: operation(output)"
# format : "map(function, list)" -> operate that fuction to every list

# return [sum(count[:x]) for x in nums]
# is same as
# return list(map(lambda x: sum(count[:x])), nums)
# "nums의 각 값들(x)를 꺼내서 sum(count[:x])를 수행함" -> map
# 그리고 그 반환 형태를 list로 변환

# in blog post, remain that Korean note and also add translation(english) (and remove this comment when posting blog)