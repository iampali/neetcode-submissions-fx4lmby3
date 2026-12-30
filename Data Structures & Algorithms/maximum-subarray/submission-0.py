class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = 0
        answer = float('-inf')

        for i in nums:
            res += i
            answer = max(res, answer)
            if res < 0:
                res = 0
        return answer