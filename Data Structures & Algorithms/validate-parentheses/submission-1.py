class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        pair={
            ')':'(',
            '}':'{',
            ']':'['
        }
        for char in s:
            # print('curr char ',char)
            if char not in pair:
                stack.append(char)
            elif not stack or stack.pop()!=pair[char]:
                return False

        return not stack