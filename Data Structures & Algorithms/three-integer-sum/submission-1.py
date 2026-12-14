class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        my_arr = sorted(nums)
        result = []

        for i in range(len(my_arr) - 2):
            if i > 0 and my_arr[i] == my_arr[i - 1]:
                continue

            j = i + 1
            k = len(my_arr) - 1
            target = -my_arr[i]

            while j < k:
                pair_sum = my_arr[j] + my_arr[k]

                if pair_sum < target:
                    j += 1
                elif pair_sum > target:
                    k -= 1
                else:
                    result.append([my_arr[i], my_arr[j], my_arr[k]])
                    j += 1
                    k -= 1

                    while j < k and my_arr[j] == my_arr[j - 1]:
                        j += 1
                    while j < k and my_arr[k] == my_arr[k + 1]:
                        k -= 1

        return result