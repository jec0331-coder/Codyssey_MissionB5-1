

bucketList
initialBucketSize = 10;  # 최대 버킷 사이즈
LOAD_FACTOR_THRESHOLD = 0.75  # 로드팩터 임계값

def __init__():
    global bucketList
    bucketList = [[] for _ in range(initialBucketSize)]  # 초기 버킷 사이즈



def hash_function(key):
    # 해시함수; 키값을 해싱해서 인덱스값 반환;
    return len(key) % len(bucketList)


#버킷 사이즈 늘리기
def resize_buckets():
    global bucketList
    # 버킷 사이즈 2배로 늘리고;
    new_bucket_size = len(bucketList) * 2
    new_buckets = [[] for _ in range(new_bucket_size)]
    
    # 기존 키값들 위치 새로 계산, 할당;
    for nodeList in bucketList:
        for node in nodeList:
            index = hash_function(node.data.key) #% new_bucket_size
            new_buckets[index].append(node)
    
    # 기존 버킷=새 버킷;
    bucketList = new_buckets



#put; 
def put(node):
    import doubleLinkedList
    
    # 로드팩터 체크;
    volume=0
    for nodeList in bucketList:
        volume += len(nodeList)
            
    load_factor = volume / len(bucketList)
    
    
    if load_factor > LOAD_FACTOR_THRESHOLD:
        # 리사이즈 로직
        resize_buckets()
        
        


    index = hash_function(node.data.key)
    bucketList[index].append(node)

    ## 해시 함수 돌려서 나온 인덱스값으로;
    #index = hash_function(key)
    ## 리스트에 있는지 탐색;
    ##for nodeList in bucketList:
    #for node_i in bucketList[index]:
    #    if node_i.data.key == key:
    #        # 이미 있으면; 값 덮어씌우고;
    #        node_i.data.value = value
    #        return True
            

    ## 없으면; 버킷[인덱스]인 리스트에 추가;
    #new_node = doubleLinkedList.Node(doubleLinkedList.Data(key, value))
    #bucketList[index].append(new_node)
    #return False





def searchNode(key):
    # 해시함수 돌려서 인덱스 찾고
    index = hash_function(key)
    # 버킷[].리스트에 있는지 탐색;
    for node_i in bucketList[index]:
        if node_i.data.key == key:
            return node_i
    # 없으면 널값? 반환;
    return None
#get;
def get(key):
    # 해시함수 돌려서 인덱스 찾고
    index = hash_function(key)
    # 버킷[].리스트에 있는지 탐색;
    for node_i in bucketList[index]:
        if node_i.data.key == key:
            return node_i.data.value
    # 없으면 널값? 반환;
    return None


#remove
def remove(key):
    # 해시함수 돌려서 인덱스 찾고
    index = hash_function(key)
    # 버킷[].리스트에 있는지 탐색;
    for node_i in bucketList[index]:
        if node_i.data.key == key:
            # 있으면 해시 테이블에서 삭제
            bucketList[index].remove(node_i)
            return True
    # 없으면 경고 반환;
    return False


#contains
def contains(key):
    # 해시함수 돌려서 인덱스 찾고
    index = hash_function(key)
    # 버킷[].리스트에 있는지 탐색;
    for node_i in bucketList[index]:
        if node_i.data.key == key:
            #있으면 트루 반환;
            return True
    # 없으면 펄스 반환;
    return False



#keys
def keys():
    # 모든 버킷을 순회하면서 키들을 수집;
    key_list = []
    #버킷[]
    for nodeList in bucketList:
        # 버킷[].리스트의 요소들; 전부 출력;
        for node_i in nodeList:
            key_list.append(node_i.data.key)
    return key_list


#size; 버킷 개수, 데이터 개수; 둘 다 리턴;
def size():
    # 버킷 개수
    bucket_count = len(bucketList)
    # 데이터 개수
    data_count = sum(len(nodeList) for nodeList in bucketList)
    return bucket_count, data_count
