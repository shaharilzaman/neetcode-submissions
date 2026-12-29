from typing import List
import collections

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #breath first search question
        #need to intitalize a queue, row, cols 
        #need to keep track of how many fresh adn rotten fruit there are 
        #add rotten to the queue since tracks the minute aspect
        #actualy bfs stpes
        #while loop for q and also number of fresh fruits 
        #go through each neighboring r,c and check
            #is within row and col, check if that specifci fruit is sitll fresh
                #if those hold, add to the queue and change the num of fruits
        #return the minutes ONLY IF fresh = 0

        rows = len(grid)
        cols = len(grid[0])
        q = collections.deque()
        fresh = 0
        mins = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append((r,c))
        
        directions = [[1,0], [0,1], [-1,0], [0,-1]]
        while q and fresh > 0:
            for i in range(len(q)): #this is how we get each minute worth
                r,c = q.popleft()
                for dr, dc in directions:
                    row = r + dr
                    col = c + dc
                    if row in range(rows) and col in range(cols) and grid[row][col] == 1:
                        grid[row][col] = 2
                        q.append((row,col))
                        fresh -= 1
            mins += 1
        
        return mins if fresh == 0 else -1                
