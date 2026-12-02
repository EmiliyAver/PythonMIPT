class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        p = [0] + flowerbed + [0]
        for i in range (1, len(p)-1):
            if p[i-1]==0 and p[i]==0 and p[i+1]==0:
                p[i]=1
                n-=1
                if n<=0:
                    return True
        return n<=0