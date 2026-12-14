class Solution:
    def calPoints(self, ops: list[str]) -> int:
        st=[]
        for i in range(len(ops)):
            if(ops[i]=='+'):
                st.append(st[-1]+st[-2])
            elif(ops[i]=='D'):
                st.append((st[-1])*2)
            elif(ops[i]=='C'):
                st.pop()
            else:
                st.append(int(ops[i]))
        return sum(st)
        

