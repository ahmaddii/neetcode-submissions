class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        output = [1] * len(nums) # it gives 1,1,1,1

        prefix_value = 1 # so on left if 0 so 1

        # prefix loop for left side 

        for i in range(len(nums)): # 0,1,2,3

            output[i] = prefix_value
            prefix_value = nums[i] * prefix_value

            # pehle output mein value dale ge phir prefix update hogi

            # [1,1,1,1]
            # 0 = 1
            # 1 = 1
            # 2 = 2
            # 3 = 8 
            
            # updated output list [1,1,2,8]
           

        # loop for suffix right side
# [8 12,24,48]
        suffix_value = 1 #[]

        for i in range(len(nums)-1,-1,-1): 
            # from reverse 3,2,1,0
            output[i] = output[i] * suffix_value 
            
            suffix_value = nums[i] * suffix_value

        return output





        