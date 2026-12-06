class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st=[]
        op_set=set(["*","-","+","/"])
        for token in tokens:
            if token in op_set:
                b,a=st.pop(),st.pop()
                st.append(self.evalExp(a,b,token))
            else:
                st.append(int(token))
        return st[-1]

    def evalExp(self,a,b,op)->int:
        if op=="*":
            return a*b
        elif op=="+":
            return a+b
        elif op=="/":
            return int(a/b)
        else:
            return a-b

        