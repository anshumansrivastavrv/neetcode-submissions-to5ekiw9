class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []

        def dfs(i, path):
            if i == len(s):
                res.append(path[:])
                return

            for j in range(i, len(s)):
                word = s[i:j+1]

                if word == word[::-1]:
                    path.append(word)
                    dfs(j + 1, path)
                    path.pop()

        dfs(0, [])
        return res