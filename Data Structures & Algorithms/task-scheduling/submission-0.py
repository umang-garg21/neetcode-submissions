class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # 26 possible tasks: fixed
        # least idles when the same tasks are the farthest apart.
        
        schedule=[]
        # brute force: 26 counters, reset at each occurence to n.
        # choose the character with 0 counter

        # get the track of which elements are free to populate. O(n) vs O(logm)
        # keep track of when the active_index becomes available again.

        # maintain max-heap for popping in O(logm), queue for time when it become available.
        counts = Counter(tasks)
        counts=[-x for x in counts.values()]
        heapq.heapify(counts)

        time =0
        q = deque()
        while counts or q:
            time+=1

            if counts:
                ele= heapq.heappop(counts)
                ele+=1
                if ele!=0:
                    q.append((ele, time+n))
            
            if q and time==q[0][1]:
                ele, _ = q.popleft()
                heapq.heappush(counts, ele)

            #print("time", time)
        return time
    
