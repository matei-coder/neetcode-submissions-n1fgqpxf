class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        st = deque()

        n = len(temperatures)
        ans = n * [0]

        for i in range(n):
            t = temperatures[i]
            while st and temperatures[st[-1]] < t:
               ans[st[-1]] = i - st[-1]
               st.pop()
            st.append(i)
            
        return ans


        