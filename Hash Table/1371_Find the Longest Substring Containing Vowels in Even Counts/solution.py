class Solution:
    def findTheLongestSubstring(self, s: str) -> int:
        strs = s
        states = ['00000']
        stateDict = {'00000':[0,[0]]}

        for i in range(1,len(strs)+1):
            pos = i

            temState = states[-1]
            if strs[pos-1] == 'a':
                temState = str((int(temState[0])+1)%2) + temState[1] + temState[2] + temState[3] + temState[4]
            elif strs[pos-1] == 'e':
                temState = temState[0] + str((int(temState[1])+1)%2) + temState[2] + temState[3] + temState[4]
            elif strs[pos-1] == 'i':
                temState = temState[0] + temState[1] + str((int(temState[2])+1)%2) + temState[3] + temState[4]
            elif strs[pos-1] == 'o':
                temState = temState[0] + temState[1] + temState[2] + str((int(temState[3])+1)%2) + temState[4]
            elif strs[pos-1] == 'u':
                temState = temState[0] + temState[1] + temState[2] + temState[3] + str((int(temState[4])+1)%2)
            states.append(temState)
            if temState in stateDict:
                stateDict[temState][1].append(i)
            else:
                stateDict[temState] = [0,[i]]

        maxLen = float('-inf')
        for i in range(1,len(strs)+1):
            left = stateDict[states[i-1]][0]
            while left < len(stateDict[states[i-1]][1]):
                left = left + 1
            left = left - 1
            stateDict[states[i-1]][0] = left
            temLen = stateDict[states[i-1]][1][left] - i + 1
            maxLen = max(maxLen,temLen)

        return maxLen