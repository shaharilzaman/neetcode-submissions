from typing import List, Set
import collections

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # initialize rows, cols, visited, and directions

        # define DFS(r, c, position):

            # if all characters have been matched:
                # return True

            # check if row and col are within bounds
            # check if cell has already been visited
            # check if character matches word[position]

            # mark current cell as visited

            # iterate through four neighbors:
                # recursively call DFS with position + 1
                # if any call returns True, return True

            # remove current cell from visited (backtrack)

            # return False

        # iterate through every cell in the board:
            # if DFS starting at that cell returns True:
                # return True

        # return False
        rows = len(board)
        cols = len(board[0])

        visited = set()

        directions = [[1,0], [0,1], [-1,0], [0,-1]]

        def dfs(r,c,pos):
            if pos == len(word):
                return True

            if (r not in range(rows) or c not in range(cols) or board[r][c] != word[pos]
                or (r,c) in visited):
                return False 

            visited.add((r,c))
            
            for dr, dc in directions:
                if dfs(r+dr, c+dc, pos + 1):
                    return True
            visited.remove((r,c))

            return False
        
        for r in range(rows):
            for c in range(cols):
                if dfs(r,c,0):
                    return True
        return False