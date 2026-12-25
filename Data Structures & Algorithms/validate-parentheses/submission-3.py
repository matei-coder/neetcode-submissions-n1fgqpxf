class Solution:
    def isValid(self, s: str) -> bool:

        stack : List[str] = []
        pairs = { "}" : "{" ,"]" : "[" , ")" : "(" }

        for c in s:
            
            if c in pairs:
                if not stack or stack.pop() != pairs.get(c):
                    return False
            else:
                stack.append(c)      
           
        return not stack


        