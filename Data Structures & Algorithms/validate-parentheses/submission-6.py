class Solution:
    def isValid(self, s: str) -> bool:
        top=-1
        stack=[]
        d={')':'(','}':'{',']':'['}
        
        for i in s:
            if i in d.values():
                stack.append(i)
                top+=1

            elif i in d.keys():
                if len(stack)==0:
                    return False

                if stack[top] == d[i]:
                    stack.pop()
                    top-=1

                else:
                    return False

            else:
                return False

        if len(stack)!=0:
            return False

        return True