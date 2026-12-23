class Solution:
    def reorganizeString(self, s: str) -> str:
        freq = Counter(s)
        pq = []

        for (letter , quant) in freq.items():
            heapq.heappush(pq , (-quant , letter))
        
        ans = ""
        prev = None

        while pq or prev:

            if not pq and prev:
                return ""

            quant , letter = heapq.heappop(pq)
            ans += letter
            quant += 1

            if prev:
                heapq.heappush(pq , prev)
                prev = None

            if quant!=0:
                prev = (quant , letter)

        return ans


            










        