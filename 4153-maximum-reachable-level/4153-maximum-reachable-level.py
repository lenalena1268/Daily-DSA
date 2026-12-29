class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while x < 100:
            if x < 70:
                time = fastRate
            else:
                time = slowRate 

            if t >= time:
                t = t - time
                x = x + 1
            else:
                break
        return x
