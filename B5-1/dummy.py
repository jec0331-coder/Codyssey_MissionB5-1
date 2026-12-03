import argparse
import sys

def handle_start(args):
    # 특정 조건(예: 포트 범위)이 잘못되었을 때 커스텀 경고문 출력 후 종료
    if not (1024 <= args.port <= 65535):
        parser.error("포트 번호는 1024에서 65535 사이여야 합니다.")
    print(f"서버를 {args.port}번 포트에서 시작합니다.")

def handle_stop(args):
    if args.force:
        print("서버를 강제 종료합니다.")
    else:
        print("서버를 안전하게 종료합니다.")

# 1. 메인 파서 생성
parser = argparse.ArgumentParser(description="서버 관리 CLI 도구")

# 2. 서브파서(하위 명령어) 등록 (required=True로 명령어 미입력 시 경고 출력)
subparsers = parser.add_subparsers(
    dest="command", 
    required=True, 
    help="실행할 명령어 선택"
)

# 3. 'start' 명령어 정의 및 함수 연결
parser_start = subparsers.add_parser("start", help="서버 시작")
parser_start.add_argument("--port", type=int, default=8080, help="포트 번호")
parser_start.set_defaults(func=handle_start)

# 4. 'stop' 명령어 정의 및 함수 연결
parser_stop = subparsers.add_parser("stop", help="서버 종료")
parser_stop.add_argument("--force", action="store_true", help="강제 종료 여부")
parser_stop.set_defaults(func=handle_stop)

# 5. 인자 파싱 및 분기 실행
args = parser.parse_args()
args.func(args)














from collections import deque
def print_all_ancestors(current_commit):
    if current_commit is None:
        return

    queue = deque([current_commit])
    visited = {current_commit}  # 이미 출력한 조상 중복 방지

    while queue:
        curr = queue.popleft()
        print(curr.commit_id)

        # 부모 노드 리스트를 순회하며 큐에 추가
        for parent in curr.parents:
            if parent not in visited:
                visited.add(parent)
                queue.append(parent)





from collections import deque

class CommitNode:
    def __init__(self, commit_id: str, parents: list['CommitNode'] = None):
        self.commit_id = commit_id
        self.parents = parents if parents is not None else []

    def __repr__(self):
        return self.commit_id

def find_shortest_path_bfs(start: CommitNode, target: CommitNode) -> list[CommitNode]:
    if start is None or target is None:
        return []
    
    # 시작과 도착이 같은 경우
    if start == target:
        return [start]

    # 큐에는 '지금까지 거쳐온 경로 리스트'를 통째로 담습니다.
    # 나중 커밋(target)에서 부모를 타고 과거 커밋(start)으로 역추적합니다.
    queue = deque([[target]])
    visited = {target}

    while queue:
        # 1. 대기열 맨 앞에서 현재까지 탐색한 경로 하나를 꺼냄
        current_path = queue.popleft()
        current_node = current_path[-1]

        # 2. 시작 커밋(start)에 도달했다면, 역순으로 뒤집어 [start -> ... -> target] 반환
        if current_node == start:
            return current_path[::-1]

        # 3. 현재 커밋의 부모들을 확인하며 새로운 경로를 만들어 큐 뒤에 추가
        for parent in current_node.parents:
            if parent not in visited:
                visited.add(parent)
                queue.append(current_path + [parent])

    return []  # 두 커밋 사이에 연결된 경로가 없는 경우


#커밋노드 간의 최단 경로 탐색;
from collections import deque

class CommitNode:
    def __init__(self, commit_id: str, parents: list['CommitNode'] = None):
        self.commit_id = commit_id
        self.parents = parents if parents is not None else []

    def __repr__(self):
        return self.commit_id

def find_shortest_path_bfs(start: CommitNode, target: CommitNode) -> list[CommitNode]:
    if start is None or target is None:
        return []
    
    # 시작과 도착이 같은 경우
    if start == target:
        return [start]

    # 큐에는 '지금까지 거쳐온 경로 리스트'를 통째로 담습니다.
    # 나중 커밋(target)에서 부모를 타고 과거 커밋(start)으로 역추적합니다.
    queue = deque([[target]])
    visited = {target}

    while queue:
        # 1. 대기열 맨 앞에서 현재까지 탐색한 경로 하나를 꺼냄
        current_path = queue.popleft()
        current_node = current_path[-1]

        # 2. 시작 커밋(start)에 도달했다면, 역순으로 뒤집어 [start -> ... -> target] 반환
        if current_node == start:
            return current_path[::-1]

        # 3. 현재 커밋의 부모들을 확인하며 새로운 경로를 만들어 큐 뒤에 추가
        for parent in current_node.parents:
            if parent not in visited:
                visited.add(parent)
                queue.append(current_path + [parent])

    return []  # 두 커밋 사이에 연결된 경로가 없는 경우
