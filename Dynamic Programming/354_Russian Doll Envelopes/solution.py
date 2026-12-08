class Solution:
    def updateNode(self,left,right,pos,nodeId,val,segTree):
        if left==pos and right==pos:
            segTree[nodeId-1] = max(val,segTree[nodeId-1])
            return

        mid = (left+right) // 2
        if pos <= mid:
            self.updateNode(left,mid,pos,2*nodeId,val,segTree)
        else:
            self.updateNode(mid+1,right,pos,2*nodeId+1,val,segTree)

        segTree[nodeId-1] = max(segTree[2*nodeId-1],segTree[2*nodeId])

    def queryRange(self,left,right,start,end,nodeId,segTree):
        if left==start and right==end:
            return segTree[nodeId-1]

        mid = (left+right) // 2
        if end <= mid:
            return self.queryRange(left,mid,start,end,2*nodeId,segTree)
        elif mid+1 <= start:
            return self.queryRange(mid+1,right,start,end,2*nodeId+1,segTree)
        else:
            leftMax = self.queryRange(left,mid,start,mid,2*nodeId,segTree)
            rightMax = self.queryRange(mid+1,right,mid+1,end,2*nodeId+1,segTree)
            return max(leftMax,rightMax)

    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
        heights = set()
        pairs = []

        for i in range(len(envelopes)):
            width = envelopes[i][0]
            height = envelopes[i][1]
            heights.add(height)
            pairs.append((width,-1*height))
        pairs.sort()

        heights = list(heights)
        heights.sort()
        heightId = {}
        for i in range(len(heights)):
            heightId[heights[i]] = i + 1

        segTree = [-1] * (4*len(heights))

        dp = [(1,float('-inf'))]
        self.updateNode(1,len(heights),heightId[abs(pairs[0][1])],1,1,segTree)

        for i in range(1,len(pairs)):
            skipLen = max(dp[-1])
            endPtr = heightId[abs(pairs[i][1])]
            if endPtr == 1:
                takeLen = 1
            else:
                temMax = self.queryRange(1,len(heights),1,endPtr-1,1,segTree)
                if temMax == -1:
                    takeLen = 1
                else:
                    takeLen = temMax + 1

            self.updateNode(1,len(heights),endPtr,1,takeLen,segTree)
            dp.append((takeLen,skipLen))

        return max(dp[-1])