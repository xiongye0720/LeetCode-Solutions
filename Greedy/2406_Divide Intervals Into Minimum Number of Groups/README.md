# Approach and Correctness

The code first sorts the intervals by their left endpoints, then uses binary search to test a candidate group count `mid`. `busy` maintains occupied groups ordered by their end positions, and the number of elements in `free` represents the number of free groups.

When processing an interval starting at `now`, the code first frees all groups whose end positions are less than `now`, then takes one free slot. Since the intervals are closed, an end position equal to `now` still overlaps with the current interval, so that group cannot be freed.

If no free slot is available, `mid` existing intervals all cover `now`. Together with the current interval, at least `mid + 1` groups are needed, so the check fails. If all intervals can be assigned, the grouping is valid, and the check succeeds.

With more groups, the condition is easier to satisfy. Initially, `left = 0` is infeasible and `right = n` is feasible. Binary search maintains this boundary relationship. When the two endpoints are adjacent, `right` is the minimum number of groups.

# Complexity

Let `n` be the number of intervals.

- **Time Complexity:** `O(n log^2 n)`. Sorting takes `O(n log n)`. Binary search runs for `O(log n)` rounds. Each round processes at most all intervals, with heap operations taking `O(n log n)` in total.
- **Auxiliary Space Complexity:** `O(n)`. The two heaps maintain a total of `mid` group slots, and sorting also requires `O(n)` temporary space in the worst case.