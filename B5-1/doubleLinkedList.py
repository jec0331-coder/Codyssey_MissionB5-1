class Data:
    def __init__(self, key, value):
        self.key = key
        self.value = value
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
        
    def insertFront(self, new_data):
        new_node = Node(new_data)
        new_node.next = self
        if self.prev:
            self.prev.next = new_node
            new_node.prev = self.prev
        self.prev = new_node
        #return new_node
    
    def insertAfter(self, new_data):
        new_node = Node(new_data)
        new_node.prev = self
        new_node.next = self.next
        if self.next:
            self.next.prev = new_node
        self.next = new_node
        #return new_node

    def removeNode(self):
        if self.prev:
            self.prev.next = self.next
        if self.next:
            self.next.prev = self.prev
        #return None

    def removeFront(self):
        if self.prev:
            self.prev.removeNode()
        #if self.prev:
        #    self.prev.next = self.next
        #if self.next:
        #    self.next.prev = self.prev
        #return self.next
    
    def removeAfter(self):
        if self.next:
            self.next.removeNode()
        #if self.next:
        #    self.next.prev = self.prev
        #if self.prev:
        #    self.prev.next = self.next
        #return self.prev
    
    
    def moveToFront(self):
        if self.prev:
            self.prev.next = self.next
        if self.next:
            self.next.prev = self.prev
            
        self.prev=headNode
        self.next=headNode.next
        headNode.next.prev=self
        headNode.next=self
        #self.prev = None
        #self.next = None
        #return self
    
    
headNode = Node(None)  # 헤드 노드 생성
tailNode = Node(None)  # 테일 노드 생성
#이중 연결 리스트 초기화; 헤드,테일 생성, 서로 연결
def initDoublyLinkedList():
    global headNode, tailNode
    #head = Node(None)  # 헤드 노드 생성
    #tail = Node(None)  # 테일 노드 생성
    headNode.next = tailNode   # 헤드의 다음을 테일로 연결
    tailNode.prev = headNode   # 테일의 이전을 헤드로 연결







    
        
#class DoublyLinkedList:
#    def __init__(self):
#        self.head = None
#        self.tail = None
#        self.size = 0

#    def append(self, data):
#        new_node = Node(data)
#        if not self.head:
#            self.head = new_node
#            self.tail = new_node
#        else:
#            self.tail.next = new_node
#            new_node.prev = self.tail
#            self.tail = new_node
#        self.size += 1

#    def prepend(self, data):
#        new_node = Node(data)
#        if not self.head:
#            self.head = new_node
#            self.tail = new_node
#        else:
#            new_node.next = self.head
#            self.head.prev = new_node
#            self.head = new_node
#        self.size += 1

#    def delete(self, node):
#        if not node:
#            return
#        if node == self.head:
#            self.head = node.next
#        if node == self.tail:
#            self.tail = node.prev
#        if node.prev:
#            node.prev.next = node.next
#        if node.next:
#            node.next.prev = node.prev
#        self.size -= 1

#    def find(self, data):
#        current = self.head
#        while current:
#            if current.data == data:
#                return current
#            current = current.next
#        return None

#    def display(self):
#        elements = []
#        current = self.head
#        while current:
#            elements.append(current.data)
#            current = current.next
#        print("Doubly Linked List:", elements)