class MedianFinder:

    def __init__(self):
        self.arr= []
        self.left= [] # for left side elements.. maxheap
        self.right= [] # for right side elements.. minheap

    def addNum(self, num: int) -> None:
        
        left_max= None
        right_min= None

        self.arr.append(num)

        #print("self.left before ", self.left)
        #print("self.right before", self.right)
        if len(self.left) <= len(self.right):
            # push to left heap
            heapq.heappush(self.left, -num)

            # check the condition
            if self.right and (-1*self.left[0] > self.right[0]):
                left_max= -heapq.heappop(self.left)
                heapq.heappush(self.right, left_max)
                
                if len(self.left) < len(self.right)-1:
                    right_min= heapq.heappop(self.right)
                    heapq.heappush(self.left, -right_min)

        else:
            heapq.heappush(self.right, num)

            # check the condition
            if self.left and -1*self.left[0] > self.right[0]:
                
                #swap
                left_max= -heapq.heappop(self.left)
                right_min= heapq.heappop(self.right)
                heapq.heappush(self.right, left_max)
                heapq.heappush(self.left, -right_min)
                
        #print("self.left after", self.left)
        #print("self.right after", self.right)

    def findMedian(self) -> float:

        if len(self.arr)==0:
            res= None

        if len(self.left)==len(self.right):
            left_max = -self.left[0]
            right_min= self.right[0]

            res= (left_max + right_min)/2

        elif len(self.left)> len(self.right):
            left_max = -self.left[0]
            res= left_max

        else: 
            right_min= self.right[0]
            res= right_min
        
        return res
            
    