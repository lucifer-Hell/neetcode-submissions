class MinStack:

    def __init__(self):
        self.st=[]
        self.mst=[]
        self.currMin=None

    def push(self, val: int) -> None:
        st,mst=self.st,self.mst
        # print('curr st ',st,' curr mst ',mst)
        if not len(st):
            st.append(val)
            mst.append(val)
            self.currMin=val
            return
        
        self.currMin=min(self.currMin,val)
        st.append(val)
        mst.append(self.currMin)

    def pop(self) -> None:
        st,mst,currMin=self.st,self.mst,self.currMin
        # print('curr st ',st,' curr mst ',mst)
        st.pop()
        mst.pop()
        

    def top(self) -> int:
        st,mst,currMin=self.st,self.mst,self.currMin
        # print('curr st ',st,' curr mst ',mst)
        return st[-1]
        

    def getMin(self) -> int:
        st,mst,currMin=self.st,self.mst,self.currMin
        # print('curr st ',st,' curr mst ',mst)
        return mst[-1]
        
