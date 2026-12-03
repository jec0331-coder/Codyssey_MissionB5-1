import doubleLinkedList


#Set 키 밸류;
def SetKeyAndValue(key, value):
    #ttl 만료 체크
    minHeap.removeExpiredData()
    
    #새 값의 용량 계산;
    newNode=doubleLinkedList.Node(doubleLinkedList.Data(key, value))
    new_value_size = getSize(value)

    #새 값 자체가 용량 한도보다 크면; OOM 경고출력
    if new_value_size > maxMemorySize:
        print("OOM: 새 값이 용량보다 큽니다.")
        return False


    #해시함수로 기존에 키가 있는지 확인;
    existing_node = myHash.searchNode(key)
    if existing_node is not None:
        #있으면;
        existing_node.data.value = value
        #ttl에서 삭제
        minHeap.removeData(myHash.searchNode(key))
        #lru에서 맨뒤로 빼기
        #existing_node.moveToFront()
        existing_node.removeNode()
        doubleLinkedList.headNode.insertAfter(existing_node)


    #기존 키 없으면;
    else:
        #해시.추가
        myHash.put(key, value)
        #이중연결리스트에 추가
        doubleLinkedList.headNode.insertAfter(newNode)


    #사용 용량 계산;
    used_memory = calculateUsedMemory()
    if used_memory > maxMemorySize:
        while used_memory > maxMemorySize:
            key_to_evict = doubleLinkedList.tailNode.prev.data.key
            # LRU 삭제
            doubleLinkedList.tailNode.prev.removeNode()
            # ttl에서도 삭제
            minHeap.removeData(myHash.searchNode(key_to_evict))
            # 해시맵에서도 삭제
            myHash.remove(key_to_evict)
            # evictedKeys 증가
            evictedKeys+=1
            #사용 용량 계산;
            used_memory = calculateUsedMemory()


        
        
import minHeap
import myHash
#import doubleLinkedList
def GetKey(key):
    #ttl 만료 체크
    minHeap.removeExpiredData()

    #해시.겟 호출
    value = myHash.get(key)
    #존재하면 값 출력
    if value is not None:
        print(value)
        #이중연결 리스트에서 맨앞으로 빼기
        myHash.searchNode(key).moveToFront()

    #없으면; (nill)
    else:
        print("nill")



def DeleteKey(key):
    #ttl 만료 체크
    minHeap.removeExpiredData()
    #해시.겟 호출
    node=myHash.searchNode(key)
    #있으면;
    if node is not None:
        #해시맵에서 삭제
        myHash.remove(key)
        #이중연결리스트에서도 삭제
        node.removeNode()
        #ttl에서도 삭제
        minHeap.removeData(node)
        #1 출력
        print(1)

    #없으면; 0 출력;
    else:
        print(0)



#Exist Key; 
def ExistKey(key):
    #해시 테이블에 있는지 확인;
    if myHash.contains(key):
        #있으면 1 출력;
        print(1)
    else:
        #없으면 0 출력;
        print(0)
        
        
        
#keys;
def ListKeys():
    keys = myHash.keys()
    if len(keys) == 0:
        print("No keys found.")
    else:
        for index in range(len(keys)):
            print(f"{str(index+1)}: {keys[index]}")


#DBsize;
def GetDBSize():
    #리턴된 리스트의 길이를 출력;
    keys = myHash.keys()
    print(len(keys))
    

import time
def SetTTLForKey(key, ttl):
    #ttl 만료 체크
    minHeap.removeExpiredData()

    #해시맵에 키가 있는지 확인;
    #키 없으면; 0 출력;
    if not myHash.contains(key):
        print(0)
        return

    #해시맵에 있으면; 1 출력;
    else:
        print(1)

        #최소힙에 키가 이미 있는지 확인;
        if minHeap.getExpireAt(key) is not None:
            # 있으면, 해당 데이터 값 변경
            minHeap.ChangeExpireTime(myHash.searchNode(key), time.time() + ttl)

        # 최소힙에 없으면;
        # 새 데이터 만들어서 힙에 푸쉬;
        new_node = minHeap.HeapData(time.time() + ttl, myHash.searchNode(key))
        minHeap.push(new_node)



#TTL key;
def GetTTlOfKey(key):
    minHeap.removeExpiredData()
    
    #해시맵에 키가 없으면; -2;
    if not myHash.contains(key):
        print(-2)
        return

    expireAt = minHeap.getExpireAt(key)
    #키는 있는데 ; 최소힙에 만료시간이 없으면; -1
    if expireAt == None:
        print(-1)
    #만료시간도 있으면; n값=남은 초;
    else:
        remaining_time = int(expireAt - time.time())
        print(remaining_time)
        
        
        

#사용 용량 계산(노드[]);
def getSize(nodeList):
    total_size = 0
    for node in nodeList:
        size = len(node.data.key.encode('utf-8')) + len(node.data.value.encode('utf-8'))
        total_size += size
        
    #누적값 반환;    
    return total_size



maxMemorySize=12
#메모리 바이트 한도값 설정;
def setMaxSize(size):
    global maxMemorySize
    maxMemorySize = size

def calculateUsedMemory():
    used_memory = 0
    for nodeList in myHash.bucketList:
        for node in nodeList:
            used_memory += len(node.data.key.encode('utf-8')) + len(node.data.value.encode('utf-8'))
    return used_memory

evicted_keys_count = 0
#메모리 정보 출력; 사용된 메모리, 최대 메모리값, evictedKeys개수 출력;
def PrintMemoryInfo():
    #사용된 메모리 계산;
    used_memory = calculateUsedMemory()
    print(f"Used Memory: {used_memory}")
    #최대 메모리값 출력;
    print(f"Max Memory: {maxMemorySize}")
    #evictedKeys개수 출력;
    print(f"Evicted Keys: {evicted_keys_count}")







