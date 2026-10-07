class Solution:
    def maxArea(self, heights: List[int]) -> int:
        p1 = 0
        p2 = len(heights)-1

        area = 0

        while p1 < p2:
            bar1 = heights[p1]
            bar2 = heights[p2]

            ar = min(bar1, bar2) * (p2-p1)

            if ar > area:
                area = ar

            if bar1 > bar2:
                p2 -= 1
            else:
                p1 += 1
        return area