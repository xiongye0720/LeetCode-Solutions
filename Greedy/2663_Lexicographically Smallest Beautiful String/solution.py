class Solution:
    def canPlace(self,pos,ch,chars):
        if pos-1>=0 and ch==chars[pos-1]:
            return False
        if pos-2>=0 and ch==chars[pos-2]:
            return False
        return True

    def smallestBeautifulString(self, s: str, k: int) -> str:
        charCnt = k
        chars = s

        isFound = False
        chars = list(chars)
        length = len(chars)
        ptr = length - 1
        lastChr = ord('a') + charCnt - 1

        while ptr >= 0:
            initChr = ord(chars[ptr]) + 1
            for i in range(initChr,lastChr+1):
                if self.canPlace(ptr,chr(i),chars):
                    chars[ptr] = chr(i)
                    isFound = True
                    break
            if isFound:
                break
            ptr = ptr - 1

        if isFound:
            ptr = ptr + 1
            while ptr <= length-1:
                for i in range(ord('a'),lastChr+1):
                    if self.canPlace(ptr,chr(i),chars):
                        chars[ptr] = chr(i)
                        break
                ptr = ptr + 1
            return ''.join(chars)
        else:
            return ""