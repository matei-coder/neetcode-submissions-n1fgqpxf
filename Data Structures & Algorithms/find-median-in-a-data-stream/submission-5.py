class MedianFinder:

    def __init__(self):
        self.maxPq = []
        self.minPq = []
        

    def addNum(self, num: int) -> None:
        if len(self.minPq) >= len(self.maxPq):
            heapq.heappush(self.maxPq , num)
        else:
            heapq.heappush(self.minPq , -num)

        #print (f"{self.minPq} {self.maxPq} ")

        while self.minPq and self.maxPq[0] < -self.minPq[0]:

            a = heapq.heappop(self.maxPq)
            b = heapq.heappop(self.minPq)

            heapq.heappush( self.maxPq , -b)
            heapq.heappush( self.minPq , -a)

        

        #print (f"{self.minPq} {self.maxPq}")
        #print("---")
        

    def findMedian(self) -> float:
        if len(self.minPq) == len(self.maxPq):
            return (self.maxPq[0] -
                self.minPq[0]) / 2
        else:
            return self.maxPq[0]
        