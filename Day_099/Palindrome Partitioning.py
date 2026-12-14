
class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result = []
        path = []

        def isPalindrome(sub):
            return sub == sub[::-1]

        def backtrack(start):
            if start == len(s):
                result.append(path.copy())
                return

            for i in range(start, len(s)):
                sub = s[start:i + 1]

                if isPalindrome(sub):
                    path.append(sub)

                    backtrack(i + 1)

                    path.pop()

        backtrack(0)
        return result
