class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # WHEN IS THE NEXT GREATER TEMPERATURE UPCOMING
        # [30,38,30,36,35,40,28]
        res,st=[0]*len(temperatures),[]
        for idx in range(len(temperatures)-1,-1,-1):
            # print('st ',st,' res ',res)
            currTemp=temperatures[idx]
            while len(st) and st[-1][0]<=currTemp:
                st.pop()
            if not len(st):
                res[idx]=0
            else:
                # print('adding ',st[-1][1]-idx+1)
                res[idx]=(st[-1][1]-idx)
                        # add curr elem
            st.append((currTemp,idx))
        return res

            


        