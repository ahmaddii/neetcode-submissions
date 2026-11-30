class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        output = [] # empty list in which we append the new items

        for i in range(len(nums)):

            total = 1  # by which we multiply for every position
            
            for j in range(len(nums)):

                if i == j: # if both point to same position if it is skip is otherwise calcuate the multiplaication with total 
                    continue

                total = total *nums[j]
            output.append(total)
            
        return output