class Intv:
    def __init__(self,start,end,gap):
        self.val = (start,end)
        self.dist = gap

    def __lt__(self, other):
        if self.dist == other.dist:
            return self.val[0] < other.val[0]
        else:
            return self.dist > other.dist


class Solution:
    def maxDistToClosest(self, seats: List[int]) -> int:
        seatNum = len(seats)
        ops = []
        lastPt = -1

        for item in range(seatNum):
            if seats[item] == 1:
                if lastPt == -1:
                    heapq.heappush(ops,Intv(float('-inf'),item,item))
                else:
                    heapq.heappush(ops,Intv(lastPt,item,(item-lastPt)//2))
                lastPt = item

        heapq.heappush(ops,Intv(lastPt,float('inf'),seatNum-1-lastPt))

        temIntv = heapq.heappop(ops)
        return temIntv.dist