class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        for char in s:
            # print('curr char ',char)
            if char=='(' or char=='[' or char=='{':
                stack.append(char)
                continue
            if char==')' and (len(stack)==0 or stack[-1]!='('):
                # print('returning early false 1')
                return False
            if char==']' and (len(stack)==0 or stack[-1]!='['):
                # print('stack ',stack)
                # print('returning early false 1')
                return False
            if char=='}' and (len(stack)==0 or stack[-1]!='{'):
                # print('returning early false 1')
                return False
            stack.pop()
        print('stack ',stack)
        return len(stack)==0