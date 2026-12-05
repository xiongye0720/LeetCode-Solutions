class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        strs = [s]

        maxLen = 0

        for item in strs:
            temLen = 0

            if len(item) > 0:
                left = 0
                right = 1
                # Track character counts in the window [left, right).
                charDict = {item[0]: 1}
                temLen = 1
                while right < len(item):
                    # Extend until the next character would appear three times.
                    while right < len(item):
                        if (item[right] in charDict) and charDict[item[right]] == 2:
                            break
                        if item[right] in charDict:
                            charDict[item[right]] = 2
                        else:
                            charDict[item[right]] = 1
                        right = right + 1
                    if right - left > temLen:
                        temLen = right - left
                    # Remove the leftmost character before trying to extend again.
                    if charDict[item[left]] == 2:
                        charDict[item[left]] = 1
                    else:
                        del charDict[item[left]]
                    left = left + 1

            if temLen > maxLen:
                maxLen = temLen

        return maxLen