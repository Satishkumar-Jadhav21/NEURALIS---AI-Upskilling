#6. Given an array of strings, find the longest common prefix string shared among all of them.
# https://www.geeksforgeeks.org/problems/longest-common-prefix-in-an-array5129/1


class Solution:
    def longestCommonPrefix(self, arr):
        
        if not arr:
            return ""
            
        res = ""
        
        for i in range(len(arr[0])):
            for s in arr:
                if i == len(s) or s[i] != arr[0][i]:
                    return res
            res += arr[0][i]
            
        return res