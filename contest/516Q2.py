# this is attempted code. I wasn't able to solve this question in the real contest
class Solution:
    def findDisappearedNumbers(self, nums: list[int], lower: int, upper: int) -> list[list[int]]:
        nums = sorted(nums)
        start = lower
        end = lower
        # now check for intervals
        result = []
        missing = False
        for i in range(lower,upper+1):
            if(i not in nums):
                if(i == upper):
                    result.append([start,end])
                    break
                end +=1
            else:
                if(start != end ):
                    if(start not in nums):
                        result.append([start,end-1])
                        start = end +1
                        end = end +1
                else:
                    start +=1
                    end +=1
        return result