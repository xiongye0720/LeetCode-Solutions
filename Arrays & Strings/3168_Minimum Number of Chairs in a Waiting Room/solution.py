class Solution:
    def minimumChairs(self, s: str) -> int:
        inOut = s

        seated = set()
        ptr = 0
        cnt = 0

        for item in inOut:
            if item == 'E':
                # Assign a unique ID to each arriving person.
                seated.add(ptr)
                ptr = ptr + 1
            else:
                seated.pop()

            # Peak occupancy determines the minimum number of chairs.
            cnt = max(cnt,len(seated))

        return cnt