class Solution:
    def numberOfSubstrings(self, s: str, k: int) -> int:
        strInfo = [len(s), k]
        chars = s

        freq = {}
        left = 0
        right = 0
        isOk = False
        count = 0
        while left < strInfo[0]:
            while (right<strInfo[0]) and (not isOk):
                freq[chars[right]] = freq.get(chars[right],0) + 1
                if freq[chars[right]] >= strInfo[1]:
                    right = right + 1
                    isOk = True
                    break
                right = right + 1

            if isOk:
                count = count + (strInfo[0]-right+1)
            else:
                break

            if chars[left] == chars[right-1]:
                isOk = False

            freq[chars[left]] = freq[chars[left]] - 1
            if freq[chars[left]] == 0:
                del freq[chars[left]]

            left = left + 1

        return count