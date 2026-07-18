class Solution(object):
    def findMaxLength(self, nums):
        sum_index = {0: -1}  
        running_sum = 0
        max_len = 0

        for i, num in enumerate(nums):
            running_sum += 1 if num == 1 else -1

            if running_sum in sum_index:
                length = i - sum_index[running_sum]
                max_len = max(max_len, length)
            else:
                sum_index[running_sum] = i

        return max_len
