class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)

        dp = [0] * n
        is_pal = [[False] * n for _ in range(n)]

        for end in range(n):
            dp[end] = end

            for start in range(end + 1):
                if s[start] == s[end] and (end - start <= 2 or is_pal[start + 1][end - 1]):
                    is_pal[start][end] = True

                    if start == 0:
                        dp[end] = 0
                    else:
                        dp[end] = min(dp[end], dp[start - 1] + 1)

        return dp[n - 1]