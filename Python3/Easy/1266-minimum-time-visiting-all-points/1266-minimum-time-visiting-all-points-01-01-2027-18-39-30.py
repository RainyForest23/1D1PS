# It would be good to check whether a starting point is [0,0] or other.
# But in this problem we assume that starting point is first nested list of given list

"""
NOTE
- points = [[1,1],[3,4],[-1,0]]
- diagonal(대각선) direction is efficient than vertical or horizontal
- go until cordinate of x or y is equll to target's x or y (minimum)
- we just need to know the operation quantity

"""

class Solution:
    def minTimeToVisitAllPoints(self, points: list[list[int]]) -> int:
        total_time = 0
        x1, y1 = points.pop() # it takes out a value in the end of list
        print(x1, y1) # -1 0
        while points: # this means repeat the loop until a list become empty
                      # it is same as "while len(points) > 0:"
            x2, y2 = points.pop() # 3 4 -> 1 1
            total_time += max(abs(x2-x1), abs(y2-y1))
            x1, y1 = x2, y2 # 3 4

        return total_time

"""
NOTE
- substract each coordinate then matching it among themselves
- one x and one y is equall to one diagonal
"""

# class Solution:
#     def minTimeToVisitAllPoints(self, points: list[list[int]]) -> int:
#         x1, y1 = points[0]
#         total = 0
#         for x, y in range(1, len(points)+1):
#             total += min(abs(points[x][0]-x1), abs(points[y][1])) 
            