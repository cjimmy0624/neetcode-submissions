class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        sol =[]
        size = len(nums)
        for i in range (2*size):
            sol.append(nums[i % size])
        return sol
        