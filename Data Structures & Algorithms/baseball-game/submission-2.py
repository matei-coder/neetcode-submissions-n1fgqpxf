class Solution:
    def calPoints(self, operations: List[str]) -> int:
        scores = []

        for op in operations:
            match op:
                case "+":
                    scores.append(scores[-1] + scores[-2])
                case "D":
                    scores.append(scores[-1] * 2)
                case "C":
                    scores.pop()
                case i:
                    scores.append(int(i))

            #print(scores)
        
        return sum(scores)
        