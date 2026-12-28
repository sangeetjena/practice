```
https://leetcode.com/problems/minimum-number-of-taps-to-open-to-water-a-garden/description/



Note:
1- sort starting points in ascending order, if both points are same then sort ending points in descending order.
2- when merging the intervals extend the end to the max of all intervals
3- identify the gap, if there maxend is not increasing than previous end.
```
<img width="1336" height="1111" alt="image" src="https://github.com/user-attachments/assets/47bc6ca6-b69f-45aa-a13f-06bfe7ccdf62" />


``` python
class Solution:
    def minTaps(self, n: int, ranges: list[int]) -> int:
        intervals = []

        for i, radius in enumerate(ranges):
            left = max(0, i - radius)
            right = i + radius
            intervals.append([left, right])

        intervals.sort(key=lambda x: (x[0], -x[1]))

        i = 0
        count = 0
        end = 0

        while end < n:
            maxend = end

            # Examine every interval reachable with current coverage.
            while i < len(intervals) and intervals[i][0] <= end:
                maxend = max(maxend, intervals[i][1])
                i += 1

            # No available tap extends coverage.
            if maxend <= end:
                return -1

            # Select the farthest-reaching tap.
            count += 1
            end = maxend

        return count

```

