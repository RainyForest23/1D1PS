# Brute Force
# :checking all possible cases.
# if we select first index's value, then substract that value from target then find it among other indices.

# I Think it is very easy solution and its time complexsity will be O(n^2)


class Solution(object):
    def twoSum(self, nums, target):
        ans = []
        for i, x in enumerate(nums):
            fnd = target - x
            for j, v in enumerate(nums[i+1:], start = i+1):
            # I want to start from a value very next to the prior value. In this case, we can use slicing
            # be careful to use num+1 to slicing. that is not the index.
                if v == fnd:
                    ans.append(i)
                    ans.append(j)
                    return ans
        
# Lets find better soltion.
# Hash map : in Python, this is Ditionary

"""
NOTE
- using empty hashmap
- if diff is in dict, return thier indices
- if there's no diff in dict, just append the value
"""

class Solution(object):
    def twoSum(self, nums, target):
        d = {}
        for i, v in enumerate(nums):
            if target - v in d:
                return i, d[target-v]
            else:
                d[v] = i
    
# example
# input: nums = [3,2,4], target = 6
# d = {3:0, 2:1, 4:2}
# I always confused when I use hashmap to represent original indices to value of dictionary(cuz first it goes to list's(nums) value and take it to the key of dictionary. It seems like switched.)

# Reference
# scores = {"alice": 90, "bob": 85}
# print(scores["alice"])          # 90 (키가 없으면 KeyError)
# print(scores.get("charlie"))     # None (키가 없어도 에러 안 남)
# print(scores.get("charlie", 0))  # 0 (기본값 지정)


# If you want to have just single value of specific key, use dict[key] of dict.get[key]

# but if you want to use iterate of dictionary, the set of (key, value), use dict.items() with iteration
# for i, v in dict.items():
