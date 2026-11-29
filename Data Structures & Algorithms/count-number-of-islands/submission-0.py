class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        # DFS on 0,0 
        #find the connected entries for the currently exploring island
        # condition to break: total 1's in the grid are exhausted.

        ctr_1s=0
        dirs= [(-1,0), (0,-1), (+1,0), (0,+1)]

        rows, cols= len(grid), len(grid[0])
        visited=[[False for _ in range(cols)] for _ in range(rows)]
        
        def rec_dfs(i,j):
            if visited[i][j]==True:
                return
            visited[i][j]=True
            #ctr_1s+=1 
            # run rec_dfs on it. 

            for dx,dy in reversed(dirs):
                x= i+dx
                y= j+dy
                if x>=0 and x<rows and y>=0 and y<cols:
                    #print("visited[x][y],grid[x][y]",visited[x][y],grid[x][y])
                    if visited[x][y]==False and grid[x][y]=="1":
                        #print("i,j,x,y", i,j,x,y)
                        #print(" HERE rec_dfs({x},{y})",x,y )
                        rec_dfs(x,y)
                        #print("num", num)
            return

        num=0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j]!="1" or visited[i][j]==True:
                    continue
                
                num+=1
                rec_dfs(i,j)
                

  
        return num

