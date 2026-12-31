class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        result = Counter(str(n))
        a = min(result.values())
        b = []
        for i in result:
            if result[i] == a:
                b.append(i)
        
        return int(min(b))


        
            
