class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        dir=[[-1,0],[1,0],[0,1],[0,-1]]
        row,col=len(grid),len(grid[0])

        def dfs(r,c):
            if (r<0 or c<0 or r>=row or c>=col or grid[r][c]=='0'):return

            grid[r][c]="0"

            for dr,dc in dir:
                dfs(r+dr,c+dc)

        res=0

        for i in range(row):
            for j in range(col):
                if grid[i][j]=="1":
                    dfs(i,j)
                    res+=1
        
        return res
