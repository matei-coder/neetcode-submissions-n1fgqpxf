class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        trips_ = sorted( 
            (from_ ,to, numPass ) 
            for (numPass , from_ , to) in trips
        )

        time = i = 0
        n = len(trips)
        carrying = []
        load = 0

        while i < n:

            from_ , to , numPass = trips_[i]

            while carrying and carrying[0][0] <= from_ :
                _,outPass = heapq.heappop(carrying)
                load-=outPass

            if load+numPass <= capacity:
                load+= numPass
                heapq.heappush(carrying , (to , numPass))
            else:
                return False
                  
            i+=1

        
        return True

 
            
            
             


        