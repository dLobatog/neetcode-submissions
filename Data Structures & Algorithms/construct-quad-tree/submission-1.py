
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight


class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        ROWS, COLS = len(grid), len(grid[0])

        def zerosOrOnes(rows_range, cols_range):
            zeros = 0
            ones = 0
            # topLeft: if all zeros, or all ones, set it to leaf and val
            for r in rows_range:
                for c in cols_range:
                    if grid[r][c] == 0:
                        zeros += 1
                    elif grid[r][c] == 1:
                        ones += 1

            if ones == 0:
                return Node(val=0, isLeaf=True)
            elif zeros == 0:
                return Node(val=1, isLeaf=True)
            
            root = Node(val=1, isLeaf=False)

            r = len(rows_range) // 2
            c = len(cols_range) // 2

            root.topLeft = zerosOrOnes(rows_range[:r], cols_range[:c])
            root.topRight = zerosOrOnes(rows_range[:r], cols_range[c:])
            root.bottomLeft = zerosOrOnes(rows_range[r:], cols_range[:c])
            root.bottomRight = zerosOrOnes(rows_range[r:], cols_range[c:])

            return root

        return zerosOrOnes(range(ROWS), range(COLS))