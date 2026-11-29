class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # Do DFS and keep track of area

        rows, cols =len(grid), len(grid[0])
        visited=[[False for _ in range(cols)] for _ in range(rows)]

        dirs=((-1,0), (0,-1), (1,0), (0,1))

        def rec_dfs(i,j,area):
            
            if visited[i][j]==True:
                return area
            
            visited[i][j]=True
            area+=1 

            for dx,dy in dirs:
                x,y = i+dx, j+dy
                if x>=0 and x<rows and y>=0 and y<cols:
                    if visited[x][y]==False and grid[x][y]==1:
                        print("i,j,x,y,area", i,j,x,y,area)
                        area = rec_dfs(x,y,area)
                        

            return area

        max_area=0
        for i in range(rows):
            for j in range(cols):
                area=0
                if visited[i][j]==False and grid[i][j]==1:
                    area=rec_dfs(i,j,area)
                    max_area = max(max_area, area)
        
        return max_area

        

