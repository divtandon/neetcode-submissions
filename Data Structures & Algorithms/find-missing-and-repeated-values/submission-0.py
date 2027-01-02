class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        seen = set()
        for row in grid:
            for n in row:
                if n in seen:
                    repeated = n
                seen.add(n)

        size = len(grid)
        for x in range(1, size* size +1):
            if x not in seen:
                    return[repeated,x]