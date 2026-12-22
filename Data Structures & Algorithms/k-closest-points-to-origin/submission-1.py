class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        ans = []

        for point in points:
            currPoint = Point(point)
            heapq.heappush(heap , currPoint)


        for _ in range(k):
            currPoint = []
            p = heapq.heappop(heap)

            currPoint.append(p.x)
            currPoint.append(p.y)

            ans.append(currPoint)

        return ans

        

class Point:

    def __init__(self , coor):
        self.x = coor[0]
        self.y = coor[1]

    def __lt__(self , other):
        return self.dist() < other.dist()
        
    def dist(self) -> float:
        return math.sqrt(self.x**2 + self.y**2)