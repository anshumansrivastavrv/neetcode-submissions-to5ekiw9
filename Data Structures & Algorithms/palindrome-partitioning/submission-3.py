class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []

        def dfs(start, curr):
            if start == len(s):
                res.append(curr[:])
                return

            for j in range(start, len(s)):
                sub = s[start:j+1]

                if sub == sub[::-1]:
                    curr.append(sub)
                    dfs(j+1, curr)
                    curr.pop()

        dfs(0, [])
        return res