from collections import defaultdict
class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        edges = defaultdict(list)
        for u , v , w in flights:
            edges[u].append((w , v))
        minheap = [(0 , src, -1)]
        dist = [[float('inf')]*(k+5) for _ in range(n)]
        dist[src][0]=0
        while minheap:
            w1 , n1 , k1 = heapq.heappop(minheap)
            if dst==n1:
                return w1
            if k1==k or dist[n1][k1+1]<w1:
                continue
            for w2 , n2 in edges[n1]:
                nxtW = w2 + w1
                nxtK = k1+1
                if dist[n2][nxtK+1]>nxtW:
                    dist[n2][nxtK+1]=nxtW
                    heapq.heappush(minheap , (nxtW, n2 , nxtK))
        return -1