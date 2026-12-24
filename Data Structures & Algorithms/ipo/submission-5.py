class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        
        objects = [(cost, profit)
           for (profit, cost) in (zip(profits, capital))]
        objects = sorted(objects)

        best = []
        objN = ix = 0
        ans = []

        

        while objN < k:
            #print(f"{ix} < {len(objects)} si {w} >= {objects[ix][0]}")
            while ix < len(objects) and w >= objects[ix][0]:
                cost , profit = objects[ix]
                heapq.heappush(best , -profit)
                ix+=1

            #print(best)

            if not best:
                break

            profit = -heapq.heappop(best)

            if profit > 0 :
                w += profit
                objN += 1
            else:
                break


        return w


            

        