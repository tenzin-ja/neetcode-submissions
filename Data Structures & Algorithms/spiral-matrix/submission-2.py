class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        top = 0
        left = 0
        right = len(matrix[0]) - 1
        bottom = len(matrix) - 1
        output = []

        while left <= right and top <= bottom:

            # Move right
            for r in range(left, right + 1):
                output.append(matrix[top][r])
            top += 1

            # Move down
            for d in range(top, bottom + 1):
                output.append(matrix[d][right])
            right -= 1

            # Move left
            #check if boundaries cross, the loop doesn't check top and bottom so we could repeat
            if top <= bottom:
                for l in range(right, left - 1, -1):
                    output.append(matrix[bottom][l])
                bottom -= 1

            # Move up
            #same logic here, loop doesn't check for left and right, so we can get repeats
            if left <= right:
                for t in range(bottom, top - 1, -1):
                    output.append(matrix[t][left])
                left += 1

        return output