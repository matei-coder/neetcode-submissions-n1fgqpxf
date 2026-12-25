class Solution:
    def isValid(self, s: str) -> bool:

        stack : List[str] = []

        for c in s:

            match c:
                case "{"|"("|"[":
                    stack.append(c)
                
                case "}":
                    if not stack:
                        return False
                    if stack[-1] != "{":
                        return False
                    else:
                        stack.pop()
                case ")":
                    if not stack:
                        return False
                    if stack[-1] != "(":
                        return False
                    else:
                        stack.pop()
                case "]":
                    if not stack:
                        return False
                    if stack[-1] != "[":
                        return False
                    else:
                        stack.pop()

        return not stack


        