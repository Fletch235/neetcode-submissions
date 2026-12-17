class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        arr = []
        for row in matrix:
            arr.extend(row)
        
        l = 0
        r = len(arr) - 1
        print(arr[l + (r - l) // 2] == target)

        while l <= r:
            mid = (l + (r - l) // 2)
            if arr[mid] == target:
                return True
            elif arr[mid] < target:
                l = mid + 1
            else:
                r = mid

            if mid == l:
                break
        return False