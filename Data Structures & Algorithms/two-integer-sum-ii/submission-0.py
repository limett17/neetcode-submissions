class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Индекс начинается с 1

        found = False
        left = 0
        right = len(numbers) -1
        while not found:
            if numbers[left] + numbers[right] > target:
                right -=1
            elif numbers[left] + numbers[right] < target:
                left +=1
            else:
                found = True
                return [left+1, right+1]
