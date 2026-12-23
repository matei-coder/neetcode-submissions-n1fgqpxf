class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:

        pq = []
        ans = ""

        for count , char in [[-a , 'a'] , [-b , 'b'] , [-c , 'c']]:
            if count < 0:
                heapq.heappush(pq , (count , char))

        while pq:
            print(pq)
            count, char = heapq.heappop(pq)
            if len(ans) > 1 and ans[-1] == ans[-2] == char:
                if not pq:
                    break

                count2 , char2 = heapq.heappop(pq)
                

                ans += char2
                count2 += 1

                if count2:
                    heapq.heappush(pq , (count2 , char2))

            else:
                ans += char
                count += 1

            if count:
                heapq.heappush(pq , (count , char))


        return ans




        