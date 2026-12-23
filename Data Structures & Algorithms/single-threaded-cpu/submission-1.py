class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:

        pending = sorted(
            (start , duration , idx) 
            for idx , (start , duration ) in enumerate(tasks)
        )

        avalabile = []
        order = []
        i = time = 0
        n = len(pending)

        while i < n or avalabile:
        
            if not avalabile:
                time = max(time, pending[i][0])

            while i < n and pending[i][0] <= time :

                _ , duration , idx = pending[i]

                heapq.heappush(avalabile, (duration, idx))
                i+=1

            duration, idx = heapq.heappop(avalabile)

            order.append(idx)
            time += duration

        return order





        