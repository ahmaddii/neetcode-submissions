class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l,r = 0,len(numbers) - 1

        while(l < r):
            calSum = numbers[l] + numbers[r]

            if calSum > target:
                r -= 1
            elif calSum < target:
                l +=1 
            else:
                return [l+1,r+1]
        