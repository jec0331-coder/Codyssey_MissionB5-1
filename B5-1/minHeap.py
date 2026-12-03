class HeapData:
    def __init__(self, expireAt, node):
        self.expireAt = expireAt
        self.node = node



def push(heapData):
    minHeapList.append(heapData)
    heapifyUp(len(minHeapList) - 1)


def heapifyUp(index):
    parent_index = (index - 1) // 2
    while index > 0 and minHeapList[parent_index].expireAt > minHeapList[index].expireAt:
        minHeapList[parent_index], minHeapList[index] = minHeapList[index], minHeapList[parent_index]
        index = parent_index
        parent_index = (index - 1) // 2





def pop():
    if len(minHeapList) == 0:
        return None
    root_value = minHeapList[0]
    last_value = minHeapList.pop()
    if len(minHeapList) > 0:
        minHeapList[0] = last_value
        heapifyDown(0)
    return root_value


def heapifyDown(index):
    while True:
        left_child_index = 2 * index + 1
        right_child_index = 2 * index + 2
        smallest_index = index

        if left_child_index < len(minHeapList) and minHeapList[left_child_index].expireAt < minHeapList[smallest_index].expireAt:
            smallest_index = left_child_index
        if right_child_index < len(minHeapList) and minHeapList[right_child_index].expireAt < minHeapList[smallest_index].expireAt:
            smallest_index = right_child_index
        
        if smallest_index == index:
            break
        
        minHeapList[index], minHeapList[smallest_index] = minHeapList[smallest_index], minHeapList[index]
        index = smallest_index




          




def peek():
    if minHeapList[0] is not None:
        return minHeapList[0]
    return None
def size():
    return len(minHeapList)



#힙 배열 선언; 길이=8;
minHeapList = [None] * 8


import time
#import doubleLinkedList
import myHash
# 시간 만료된 값 검토, 제거;
def removeExpiredData():
    current_time = time.time()
    while minHeapList[0] is not None and minHeapList[0].expireAt < current_time:
        # 해시함수로 키값 찾아서;
        key = minHeapList[0].node.data.key
        # 이중연결리스트에서 제거;
        minHeapList[0].node.removeNode()
        # 해시맵에서 제거;
        myHash.remove(key)
        # 최소힙에서 제거;
        #minHeapList.pop(0)
        pop()
        current_time = time.time()

def ChangeExpireTime(node, newExpireAt):
    # 최소힙에서 찾아서 expireAt 변경;
    for i in range(len(minHeapList)):
        if minHeapList[i].node == node:
            minHeapList[i].expireAt = newExpireAt
            break
        
        
        
    # 최소힙 재정렬;
    ???
    히피파이 업/다운 호출;

    for j in range(len(minHeapList) // 2 - 1, -1, -1):
        heapifyDown(j)

def removeData(node):
    # 최소힙에서 제거;
    for i in range(len(minHeapList)):
        if minHeapList[i].node == node:
            minHeapList.pop(i)
            break
    # 최소힙 재정렬;
    ???
    for j in range(len(minHeapList) // 2 - 1, -1, -1):
        heapifyDown(j)

def getExpireTime(key):
    for heapData in minHeapList:
        if heapData.node.data.key == key:
            return heapData.node.expireAt
    return None

#def push(value):
#    # 힙에 값 추가;
#    heap.append(value)
#    # 힙의 마지막 인덱스;
#    index = len(heap) - 1
#    # 부모 인덱스;
#    parent_index = (index - 1) // 2
#    # 부모가 있고, 부모보다 작으면;
#    while index > 0 and heap[parent_index] > heap[index]:
#        # 부모와 현재 노드 교환;
#        heap[parent_index], heap[index] = heap[index], heap[parent_index]
#        # 인덱스 업데이트;
#        index = parent_index
#        parent_index = (index - 1) // 2

#def pop():
#    if len(heap) == 0:
#        return None
#    # 루트 노드 저장;
#    root_value = heap[0]
#    # 마지막 노드를 루트로 이동;
#    last_value = heap.pop()
#    if len(heap) > 0:
#        heap[0] = last_value
#        index = 0
#        while True:
#            left_child_index = 2 * index + 1
#            right_child_index = 2 * index + 2
#            smallest_index = index
            
#            if left_child_index < len(heap) and heap[left_child_index] < heap[smallest_index]:
#                smallest_index = left_child_index
#            if right_child_index < len(heap) and heap[right_child_index] < heap[smallest_index]:
#                smallest_index = right_child_index
            
#            if smallest_index == index:
#                break
            
#            heap[index], heap[smallest_index] = heap[smallest_index], heap[index]
#            index = smallest_index
            
#    return root_value

