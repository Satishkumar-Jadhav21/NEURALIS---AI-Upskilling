#11. Given an integer array nums and an integer K, return the k most frequent elements. You may return the answer in any order.
# https://leetcode.com/problems/top-k-frequent-elements/description/


class Solution:
    """My Own Bucket Sort Solution!!!"""
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        occur = {}
        for num in nums:
            occur[num] = occur.get(num, 0) + 1

        bucket = [[] for _ in range(n+1)]

        for key in occur:
            bucket[occur[key]].append(key)

        res = []
        for i in range(n, 0, -1):
            if len(res) >= k:
                break
            for val in bucket[i]:
                res.append(val)
        return res