class MinStack:

    def __init__(self):
        self.st=[]
        self.mst=[]

    def push(self, val: int) -> None:
        st,mst=self.st,self.mst
        # print('curr st ',st,' curr mst ',mst)
        if not len(st):
            st.append(val)
            mst.append(val)
            return
        
        currMin=min(mst[-1],val)
        st.append(val)
        mst.append(currMin)

    def pop(self) -> None:
        st,mst=self.st,self.mst
        # print('curr st ',st,' curr mst ',mst)
        st.pop()
        mst.pop()
        

    def top(self) -> int:
        st,mst=self.st,self.mst
        # print('curr st ',st,' curr mst ',mst)
        return st[-1]
        

    def getMin(self) -> int:
        st,mst=self.st,self.mst
        # print('curr st ',st,' curr mst ',mst)
        return mst[-1]
        
