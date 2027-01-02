class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:

        st = deque()

        for asteroid in asteroids:
            if asteroid > 0:
                st.append(asteroid)
            else:
                p = -asteroid
                popped = False
                while st and st[-1] > 0:
                    if st[-1] < p:
                        st.pop()
                    elif st[-1] == p:
                        popped = True
                        st.pop()
                        break
                    else:
                        popped = True
                        break
                if not popped:
                    st.append(asteroid)

        
        return list(st)


        