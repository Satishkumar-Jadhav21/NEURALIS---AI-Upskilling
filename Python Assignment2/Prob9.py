#9. Given an array of strings, group the anagrams together. You can return the answer in any order.
#   https://leetcode.com/problems/group-anagrams/description/


class Solution:
    def groupAnagrams(self, strs):
        anagram_map = defaultdict(list)
        
        for word in strs:
            sorted_word = ''.join(sorted(word))
            anagram_map[sorted_word].append(word)
        
        return list(anagram_map.values())