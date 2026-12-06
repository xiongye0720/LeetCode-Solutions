# Approach and Correctness

Let `n` be the string length. `freq` records character frequencies in the window `[left, right)`, and `isOk` indicates whether the window contains a character that appears at least `k` times.

With `left` fixed, expand the window to the right until it first meets the condition. At this point, `right` is the smallest valid right boundary. Further expansion keeps the window valid, so adding `n - right + 1` counts all valid substrings starting at the current position.

Rightward expansion always stops as soon as the condition is met. Therefore, when the window is valid, `chars[right - 1]` appears exactly `k` times, and every other character appears fewer than `k` times. When advancing the left boundary, only removing this character can make the window invalid, so comparing `chars[left]` with `chars[right - 1]` is enough to maintain `isOk`.

# Complexity

If the right boundary has reached the end and the window still does not meet the condition, advancing the left boundary can only decrease character frequencies, so the code can stop immediately.

- **Time Complexity:** `O(n)`. Each pointer moves at most `n` times. Dictionary operations take `O(1)` time on average.
- **Auxiliary Space Complexity:** `O(1)`. The problem only allows lowercase English letters, so `freq` stores at most `26` characters.