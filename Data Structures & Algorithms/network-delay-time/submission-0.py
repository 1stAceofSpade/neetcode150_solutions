from collections import defaultdict
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        edges = defaultdict(list)
        for u , v , w  in times:
            edges[u].append((v , w))
        minheap = [(0 , k)]
        visited = set()
        t = 0
        while minheap:
            w1 , n1 = heapq.heappop(minheap)
            if n1 in visited:
                continue
            t = max(t , w1)
            visited.add(n1)
            for n2 , w2 in edges[n1]:
                if n2 not in visited:
                    heapq.heappush(minheap , (w1+w2 , n2))
        return t if len(visited)==n else -1