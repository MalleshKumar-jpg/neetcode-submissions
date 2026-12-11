class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for i in tokens:
            if i not in ("*","+","-","/"):
                stack.append(int(i))
            else:
                d2 = stack.pop()
                d1 = stack.pop()

                res=0
                match i:
                    case "+":
                        res= d1+d2
                    case "*":
                        res=d1*d2
                    case "-":
                        res = d1 - d2
                    case "/":
                        res = int(d1/d2)
                stack.append(res)
        return int(stack.pop())