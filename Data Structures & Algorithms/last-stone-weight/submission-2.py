class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        pq = stones
        heapq.heapify_max(pq)

        while len(pq) > 1:
            a = heapq.heappop_max(pq)
            b = heapq.heappop_max(pq)

            c = a - b

            if c != 0:
                heapq.heappush_max(pq , c)
        
        if not pq:
            return 0
        else:
            return pq[0]
        