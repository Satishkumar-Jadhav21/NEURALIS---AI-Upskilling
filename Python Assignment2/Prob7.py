#7. Convert a given space-separated string into CamelCase.
# https://www.geeksforgeeks.org/problems/convert-sentence-to-camel-case/1


class Solution:
    # Function to convert the given string to Camel Case
    def convertToCamelCase(self, s):
        res = ""
        cap = False

        for ch in s:
            if ch == ' ':
                cap = True
                continue

            if cap:
                res += ch.upper()
                cap = False
            else:
                res += ch

        return res