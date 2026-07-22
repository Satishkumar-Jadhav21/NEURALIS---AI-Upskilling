#3. Iterate from 1 to n and return a list where multiples of 3 are "Fizz", 5 are "Buzz", and both are "FizzBuzz".
# https://leetcode.com/problems/fizz-buzz/description/


class Solution:
    def fizzBuzz(self, n):

        ans = []

        for i in range(1, n + 1):

            if i % 3 == 0 and i % 5 == 0:
                ans.append("FizzBuzz")

            elif i % 3 == 0:
                ans.append("Fizz")

            elif i % 5 == 0:
                ans.append("Buzz")

            else:
                ans.append(str(i))

        return ans