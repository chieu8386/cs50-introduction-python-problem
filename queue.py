class Queue():
    def __init__(self):
        self.queue = []
    
    def __str__(self):
        return ",".join(self.queue)
        
    def __len__(self):
        return len(self.queue)
        
    def enqueue(self, n):
        self.queue.append(n)
            
    def dequeue(self):
        if len(self.queue) == 0:
            raise ValueError ("Queue is empty")
        return self.queue.pop(0)
           
    @property
    
    def size(self):
        return len(self.queue)
    
def main():
    q = Queue()
    q.enqueue("ABC")
    q.enqueue("DEF")
    q.enqueue("XYZ")
    print(q)
    print(len(q))
    print(q.dequeue())
    print(q)
    print(q.size)

if __name__ == "__main__":
    main()
    
    