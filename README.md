<<<<<<< HEAD

## 6주차 수업 내용

=======

> > > > > > > fa684c3ac1bfea95d8d09bb196bc2e286994af59

### 리스트의 기본 사용

리스트를 생성하고 인덱스로 원소를 확인한 뒤, `append()`를 이용해 데이터를 추가.

```python
# 문자열 5개가 들어 있는 리스트 생성
kakao = ["가나", "다라", "마바", "사아", "자차"]

print(kakao)       # 리스트 전체 출력
print(kakao[0])    # 인덱스 0인 첫 번째 항목 출력
print(kakao[4])    # 인덱스 4인 다섯 번째 항목 출력

kakao.append(None)  # 리스트 끝에 None 추가
print(kakao)        # None이 추가된 리스트 출력

kakao.append("카타")  # 리스트 끝에 문자열 "카타" 추가
```

**핵심 내용**

- 리스트의 인덱스는 `0`부터 시작한다.
- `append(값)`은 리스트의 맨 뒤에 새로운 항목을 추가한다.
- `None`은 값이 없음을 나타내는 파이썬 객체이다.

### 리스트 데이터 추가 및 변경

빈 리스트에 데이터를 추가하고, 인덱스를 이용해 각 위치의 값을 변경.

```python
kakao = []  # 빈 리스트 생성

# 리스트 끝에 데이터를 하나씩 추가
kakao.append("다현0")
kakao.append("다현1")
kakao.append("다현2")
kakao.append("다현3")
kakao.append("다현4")
print(kakao)  # 추가한 데이터 확인

kakao.append(kakao[4])  # 인덱스 4의 값을 리스트 끝에 한 번 더 추가
print(kakao)

kakao[4] = kakao[3]  # 인덱스 4의 값을 인덱스 3의 값으로 변경
print(kakao)
kakao[3] = kakao[2]  # 인덱스 3의 값을 인덱스 2의 값으로 변경
print(kakao)
kakao[2] = "삽입"     # 인덱스 2의 값을 문자열 "삽입"으로 변경
print(kakao)
```

**핵심 내용**

- `리스트.append(값)`은 리스트 끝에 값을 추가한다.
- `리스트[인덱스] = 값`은 해당 인덱스에 저장된 값을 변경한다.
- 리스트의 특정 값을 바꾸는 것은 새로운 항목을 중간에 삽입하는 것과는 다르다.

### 노드 생성과 링크 연결

연결 리스트는 각 노드가 데이터와 다음 노드에 대한 참조를 저장하는 구조.

```python
# 노드 클래스 정의
class Node():
    def __init__(self):
        self.data = None  # 노드에 저장할 데이터
        self.link = None  # 다음 노드를 가리키는 참조

node1 = Node()           # 첫 번째 노드 생성
node1.data = "다현0"     # 첫 번째 노드에 데이터 저장

node2 = Node()           # 두 번째 노드 생성
node2.data = "다현1"
node1.link = node2       # node1 다음에 node2 연결

node3 = Node()           # 세 번째 노드 생성
node3.data = "다현2"
node2.link = node3       # node2 다음에 node3 연결

node4 = Node()           # 네 번째 노드 생성
node4.data = "다현3"
node3.link = node4       # node3 다음에 node4 연결

node5 = Node()           # 다섯 번째 노드 생성
node5.data = "다현4"
node4.link = node5       # node4 다음에 node5 연결

# link를 따라가며 데이터 출력
print(node1.data, end=" ")
print(node1.link.data, end=" ")
print(node1.link.link.data, end=" ")
print(node1.link.link.link.data, end=" ")
print(node1.link.link.link.link.data, end=" ")
```

**핵심 내용**

- `data`는 노드에 저장되는 값이다.
- `link`는 다음 노드를 가리킨다. 마지막 노드의 `link`는 일반적으로 `None`이다.

### `while`문으로 연결 리스트 순회

첫 번째 노드부터 시작해 다음 노드가 존재하는 동안 링크를 따라 이동하며 모든 데이터를 출력.

```python
# 노드 클래스 정의
class Node():
    def __init__(self):
        self.data = None  # 데이터 저장 공간
        self.link = None  # 다음 노드를 가리키는 참조

node1 = Node()
node1.data = "다현0"

node2 = Node()
node2.data = "다현1"
node1.link = node2  # 다현0 -> 다현1

node3 = Node()
node3.data = "다현2"
node2.link = node3  # 다현1 -> 다현2

node4 = Node()
node4.data = "다현3"
node3.link = node4  # 다현2 -> 다현3

node5 = Node()
node5.data = "다현4"
node4.link = node5  # 다현3 -> 다현4

current = node1                 # 첫 번째 노드부터 순회 시작
print(current.data, end=" ")    # 첫 번째 노드의 데이터 출력

while current.link != None:      # 다음 노드가 존재하는 동안 반복
    current = current.link       # 다음 노드로 이동
    print(current.data, end=" ")  # 현재 노드의 데이터 출력
```

**핵심 내용**

- `current`는 현재 방문 중인 노드를 가리키는 변수이다.
- `current = current.link`는 다음 노드로 이동한다는 뜻이다.
- 마지막 노드의 `link`가 `None`이면 `while`문의 조건이 거짓이 되어 반복이 종료된다.
- 출력 결과는 `다현0 다현1 다현2 다현3 다현4`이다.

### 연결 리스트의 데이터 삽입과 삭제

기존 연결 리스트에 `솔라` 노드를 삽입하고, `다현4` 노드를 연결 흐름에서 제외.

```python
# Node class
class Node():
    def __init__(self):
        self.data = None  # 노드에 저장할 데이터
        self.link = None  # 다음 노드를 가리키는 링크

# 첫 번째 노드 생성: 앞 노드가 없으므로 링크 연결은 나중에 설정
node1 = Node()
node1.data = "다현0"

node2 = Node()
node2.data = "다현1"
node1.link = node2

node3 = Node()
node3.data = "다현2"
node2.link = node3

node4 = Node()
node4.data = "다현3"
node3.link = node4

node5 = Node()
node5.data = "다현4"
node4.link = node5

# 데이터 삽입: 다현1 뒤에 솔라 노드 추가
newNode = Node()             # 새 노드 생성
newNode.data = "솔라"        # 새 노드에 데이터 저장
newNode.link = node2.link    # 새 노드가 원래 다음 노드(node3)를 가리키도록 설정
node2.link = newNode         # node2 다음 노드를 newNode로 변경
# 연결 결과: 다현0 -> 다현1 -> 솔라 -> 다현2 -> 다현3 -> 다현4

# 데이터 삭제: 다현4 노드를 연결 흐름에서 제외
node4.link = node5.link      # node4의 링크를 node5의 링크(None)로 변경
del(node5)                   # node5 변수 삭제

# 연결된 모든 노드의 데이터 출력
current = node1              # 첫 번째 노드부터 시작
print(current.data, end=" ")
while current.link != None:   # 다음 노드가 존재하는 동안 반복
    current = current.link    # 다음 노드로 이동
    print(current.data, end=" ")  # 현재 노드의 데이터 출력
```

**핵심 내용**

- 삽입할 때는 새 노드의 `link`를 먼저 설정하고, 이전 노드의 `link`가 새 노드를 가리키도록 변경한다.
- 삭제할 때는 앞 노드의 `link`를 수정해 삭제할 노드를 연결 흐름에서 제외한다.
- `del(node5)`는 변수 `node5`를 삭제한다. 연결 리스트에서 노드를 제거할 때는 링크를 수정하는 과정이 중요하다.
- 출력 결과는 `다현0 다현1 솔라 다현2 다현3`이다.

### 노드 링크 재설정과 연결 리스트 출력

이 예제에서는 처음에 `node1.link = node1`로 자기 자신을 가리키도록 설정하지만, 이어서 `node1.link = node2`를 실행하기 때문에 첫 번째 링크는 두 번째 노드를 가리키도록 다시 설정된다. 따라서 최종 연결 구조는 정상적인 순서의 연결 리스트가 된다.

```python
# 노드 클래스 정의
class Node():
    def __init__(self):
        self.data = None  # 노드의 데이터 저장 공간
        self.link = None  # 다음 노드에 대한 참조

node1 = Node()
node1.data = "다현"
node1.link = node1       # 일단 자기 자신을 가리키도록 설정

node2 = Node()
node2.data = "다현1"
node1.link = node2       # 앞에서 설정한 링크를 node2로 변경

node3 = Node()
node3.data = "다현2"
node2.link = node3       # node2 다음에 node3 연결

node4 = Node()
node4.data = "다현3"
node3.link = node4       # node3 다음에 node4 연결

node5 = Node()
node5.data = "다현4"
node4.link = node5       # node4 다음에 node5 연결

current = node1              # 첫 번째 노드부터 순회 시작
print(current.data, end=" ") # 첫 번째 노드 데이터 출력

while current.link != None:   # 다음 노드가 있는 동안 반복
    current = current.link    # 다음 노드로 이동
    print(current.data, end=" ")  # 현재 노드 데이터 출력
```

**핵심 내용**

- 변수에 링크를 다시 할당하면 이전에 설정한 링크는 새 링크로 바뀐다.
- 이 코드에서는 `node1.link = node1` 다음에 `node1.link = node2`가 실행되므로 최종적으로 자기 자신을 가리키는 연결은 남지 않는다.
- 출력 결과는 `다현 다현1 다현2 다현3 다현4`이다.

### 스택의 개념

스택(Stack) 자료구조는 한쪽 끝이 막힌 형태, 입구가 하나이기 때문에 먼저 들어간 것이 가장 나중에 나오는 구조 (선입후출, 후입선출)

# 파이썬으로 구현하는 스택(Stack) 자료구조

파이썬 리스트와 `top` 포인터를 이용해 **스택(LIFO, Last In First Out)** 을 직접 구현한 학습용 프로젝트입니다.
스택의 동작 원리를 단계별로 이해할 수 있도록 **기본 구현**과 **함수화한 확장 구현**, 두 가지 버전을 포함합니다.

## 스택이란?

가장 나중에 들어간 데이터가 가장 먼저 나오는 **후입선출(LIFO)** 구조의 자료구조입니다.

```
push("커피")   push("녹차")   push("꿀물")   pop()
  [커피]        [녹차]        [꿀물]         [녹차]
                [커피]        [녹차]         [커피]
                              [커피]
```

## 핵심 개념

| 변수    | 설명                                                    |
| ------- | ------------------------------------------------------- |
| `stack` | 데이터를 저장하는 고정 크기 리스트 (빈 칸은 `None`)     |
| `top`   | 가장 마지막에 저장된 데이터의 인덱스 (비어 있으면 `-1`) |

## 파일 구성

| 파일            | 설명                                                               |
| --------------- | ------------------------------------------------------------------ |
| `stack-book.py` | 크기 5의 스택에 push/pop을 직접 구현한 기본 버전                   |
| `stack.py`      | 초기화, full/empty 검사, peek 등 기능을 모두 함수로 나눈 확장 버전 |

## 1. 기본 버전 (`stack-book.py`)

`top` 포인터를 직접 조작하며 스택의 원리를 확인하는 코드입니다.

1. 크기 5의 스택을 만들고 `top = -1`로 시작
2. `top`을 1 증가시킨 뒤 해당 위치에 데이터 저장 (push)
3. `top` 위치의 데이터를 꺼내고 `None`으로 비운 뒤 `top`을 1 감소 (pop)
4. `print_stack()`으로 위(top)에서 아래 순서로 출력

### 실행 결과

```
===스택 상태===
None
None
꿀물
녹차
커피
================
pop된 데이터: 꿀물
pop된 데이터: 녹차
===스택 상태===
None
None
None
None
커피
================
```

## 2. 확장 버전 (`stack.py`)

스택의 기본 연산을 함수로 분리한 버전입니다.

| 함수               | 설명                                              |
| ------------------ | ------------------------------------------------- |
| `init_stack(size)` | 지정한 크기로 스택을 초기화하고 `top`을 -1로 설정 |
| `is_full()`        | `top == len(stack) - 1`이면 스택이 가득 찬 상태   |
| `is_empty()`       | `top == -1`이면 스택이 빈 상태                    |
| `push(data)`       | `top`을 1 증가시키고 해당 위치에 데이터 저장      |
| `pop()`            | `top` 위치의 데이터를 꺼내고 `top`을 1 감소       |
| `peek()`           | 데이터를 제거하지 않고 `top` 위치의 데이터만 확인 |
| `print_stack()`    | 스택 내용을 위(top)에서 아래 순서로 출력          |

### 실행 흐름

크기 7의 스택에 `커피 → 녹차 → 꿀물 → 콜라 → 사이다`를 push한 뒤, pop을 3번, 이어서 2번 수행합니다.

```
스택 초기화 완료되었습니다. 스택 크기는7입니다.
스택이 가득 차지 않았습니다.
===스택 상태===
None
None
사이다
콜라
꿀물
녹차
커피
============
```

## 이진 트리의 순회

이진 트리의 노트 전체를 한 번 씩 방문하는것을 순회(traversal)라고 함.
노드 데이터를 처리하는 순서에 따라 전위 순회, 중위 순회, 후위 순회

### 전위 순회 (preorder traversal)

1. 현재 노드 데이터 처리
2. 왼쪽 서브 트리로 이동
3. 오른쪽 서브 트리로 이동

### 중위 순회 (inorder tarversal)

1. 왼쪽 서브 트리로 이동
2. 현재 노드 데이터 처리
3. 오른쪽 서브 트리로 이동

### 후위 순회 (postorder traversal)

1. 왼쪽 서브 트리로 이동
2. 오른쪽 서브 트리로 이동
3. 현재 노드 데이터 처리

---

# 그래프의 종류

## 무방향 그래프

## 방향 그래프

화살표로 간선 방향을 표기, 그래프의 정점 집합이 무방향 그래프와 같음

## 가중치 그래프

1. 간선마다 가중치가 다르게 부여된 그래프

## 그래프 순회

그래프의 모든 정점을 한 번씩 방문하는 것을 그래프 **순회(Graph Traversal)**라고 함.

그래프 순회 방식은 **깊이 우선 탐색**, **너비 우선 탐색**이 대표적임.

## 그래프의 인접 행렬 표현

1. 그래프를 코드로 구현할 때는 인접 행렬을 사용
2. 인접 행렬은 정방형으로 구성된 행렬 (정점이 4개인 그래프는 4x4로 표현)

### 무방향 그래프의 인접 행렬

1. 무방향 그래프의 인접 행렬은 대각선을 기준으로 서로 대칭

### 방향 그래프의 인접 행렬

1. 출발점 A에서 나가 도착점이 B, C인 칸만 1로 설정, 나머진 0으로 채운다.
   | A | B | C | D |
   | :-: | :-: | :-: | :-: |
   | 0 | 1 | 1 | 0 |
   | | | | |
   | | | | |
   | | | | |
2. 출발점 B와 C는 나가는 곳이 없으므로 모두 0을 채운다.
   | . | A | B | C | D |
   | :-: | :-: | :-: | :-: | :-: |
   | A | 0 | 1 | 1 | 0 |
   | B | 0 | 0 | 0 | 0 |
   | C | 0 | 0 | 0 | 0 |
   | D | 0 | 0 | 0 | 0 |

## 그래프의 정점 연결

1. 정점 A와 B에 연결된 간선 구현

```python
G1.graph[0][1] = 1  # (A, B) 간선
G1.graph[0][2] = 1  # (A, C) 간선
G1.graph[0][3] = 1  # (A, D) 간선

G1.graph[1][0] = 1  # (B, A) 간선
G1.graph[1][2] = 1  # (B, C) 간선
```

#### 결과

|   .   | A = 0 | B = 1 | C = 2 | D = 3 |
| :---: | :---: | :---: | :---: | :---: |
| A = 0 |   0   |   1   |   1   |   1   |
| B = 1 |   1   |   0   |   1   |   0   |
| C = 2 |   0   |   0   |   0   |   0   |
| D = 3 |   0   |   0   |   0   |   0   |

2. 같은 방식으로 C와 D를 다음과 같이 연결

```python
G1.graph[2][0] = 1  # (C, A) 간선
G1.graph[2][1] = 1  # (C, B) 간선
G1.graph[2][3] = 1  # (C, D) 간선

G1.graph[3][0] = 1  # (D, A) 간선
G1.graph[3][2] = 1  # (D, C) 간선
```

#### 결과

|   .   | A = 0 | B = 1 | C = 2 | D = 3 |
| :---: | :---: | :---: | :---: | :---: |
| A = 0 |   0   |   1   |   1   |   1   |
| B = 1 |   1   |   0   |   1   |   0   |
| C = 2 |   1   |   1   |   0   |   1   |
| D = 3 |   1   |   0   |   1   |   0   |

## 무방향 그래프 예시

```python
class graph():
    def __init__(self, size):
        self.SIZE = size
        self.graph = [[0 for _ in range(size)] for _ in range(size)]

G1, G3 = None, None

G1 = graph(4)
G1.graph[0][1] = 1
G1.graph[0][2] = 1
G1.graph[0][3] = 1

G1.graph[1][0] = 1
G1.graph[1][2] = 1

G1.graph[2][0] = 1
G1.graph[2][1] = 1
G1.graph[2][2] = 1

G1.graph[3][0] = 1
G1.graph[3][2] = 1

print('## G1 무방향 그래프 ##')
for row in range(G1.SIZE):
    for col in range(G1.SIZE):
        print(G1.graph[row][col], end=" ")
    print()
```

### 그래프 개선

- 무방향 그래프를 인접 행렬로 구성핼 때 사람 이름, 도시 이름으로 구성 가능.
  (변수명 작성할때 한글보단 영문 사용 추천 바이트 수가 틀려 오류가 발생할 수 있음.)

## 깊이 우선 탐색의 구현

**깊이 우선 탐색 구현을 위한 준비**

- 깊이 우선 탐색을 구현하려면 스택을 사용해야 함.
- 코드를 좀 더 간략히 하고자 별도의 `top`을 사용하지 않고 `append()`로 푸시, `pop()`으로 팝하는 스택을 사용.

```py
stack = []
stack.append(1)  # push(1) 효과
data = stack.pop()  # data = pop() 효과

if len(stack) == 0:
    print('스택이 비었음')
```

- visitedAry 배열에 방문 정점을 저장, visitedAry 배열에 해당 정점이 있다며 방문한 적이 있는 것으로 처리.

```py
visitedAry = []
visitedAry.append(0)  # 정점 A(번호 0)를 방문했을 때
visitedAry.append(1)  # 정점 B(번호 1)를 방문했을 때

if 1 in visitedAry :
    print('A는 이미 방문함')

for i in visitedAry :
    print(chr(ord('A') + i), end = " ")
```

**깊이 우선 탐색의 단계별 구현**

- 간단한 그래프를 깊이 우선 탐색하는 과정 구현 예:

  |   .   | A = 0 | B = 1 | C = 2 | D = 3 |
  | :---: | :---: | :---: | :---: | :---: |
  | A = 0 |   0   |   0   |   1   |   1   |
  | B = 1 |   0   |   0   |   1   |   0   |
  | C = 2 |   1   |   1   |   0   |   1   |
  | D = 3 |   1   |   0   |   1   |   0   |

- 첫 번째 정점을 방문하는 것부터 시작하여 1 ~ 6 이동을 단계별로 구현

0. 첫 번째 정점 방문

```py
current = 0  # 시작 정점
stack.append(current)
visitedAry.append(current)
```

1. 과정 (정점 C 방문)

```py
next = None
for vertex in range(4):
    if G1.graph[current][vertex] == 1:
        next = vertex
        break

current = next
stack.append(current)
visitedAry.append(current)
```

2. 과정 (정점 B 방문)

```py
next = None
for vertex in range(4):
    if G1.graph[current][vertex] == 1:
        if vertex in visitedAry :    # 방문한 적이 있는 정점이면 탈락
            pass
        else:                        # 방문한 적이 없으면 다음 정점으로 지정
            next = vertex
            break

current = next
stack.append(current)
visitedAry.append(current)
```

3. 과정 (되돌아오는 이동)

```py
next = None
for vertex in range(4):
    if G1.graph[current][vertex] == 1:
        if vertex in visitedAry :    # 방문한 적이 있는 정점이면 탈락
            pass
        else:                        # 방문한 적이 없으면 다음 정점으로 지정
            next = vertex
            break

if next != None:                     # 다음에 방문할 정점이 있는 경우
    current = next
    stack.append(current)
    visitedAry.append(current)
else:                                # 다음에 방문할 정점이 없는 경우
    current = stack.pop()
```

### 최소 신장 트리 개념

- **신장 트리(Spanning Tree)**는 최소 간선으로 모든 정점이 연결되는 그래프
- 최소 비용 신장 트리는 가중치 그래프에서 만들 수 있는 신장 트리 중 **합계가 최소**인 것
- 구현하는 방법은 **프림(Prim) 알고리즘**, **크루스컬(Kruskal) 알고리즘** 등이 있음

---

# 재귀 호출

- **재귀 호출(Recursive Call)**은 함수가 **자기 자신을 다시 호출**하는 방식이다.
- 큰 문제를 같은 형태의 더 작은 문제로 쪼개어 해결할 때 유용.

## 종료 조건과 재귀 단계

- 종료 조건 (Base Case) : 더 이상 자기 자신을 호출하지 않고 멈추는 조건.
- 재귀 단계 (Recursive Case) : 문제를 조금씩 줄여가며 자기 자신을 호출하는 부분.

  <sub>(종료 조건이 없거나 도달하지 못 하면 함수가 무한히 호출되어 `Recursive Error`가 발생한다.)</sub>

---

### 재귀 호출로 구현한 구구단 출력

```py
def gugu(dan, num):
    print("%d x %d = %d" % (dan, num, dan*num))
    if num < 9:
        gugu(dan, num+1)


for dan in range(2, 10) :
    print("## %d단 ##" % dan)
    gugu(dan, 1)
```

#### 코드 설명

`gugu(dan, num)` 함수

1. `dan x num = 결과`를 출력.
2. `num < 9`이면 `num + 1`로 `gugu`를 **다시 호출**. (재귀 단계)
3. `num`이 9가 되면 `if` 조건이 거짓이 되므로 호출을 멈춤. (종료 조건)

바깥 `for` 반복문

1. `dan`을 2부터 9까지 바꿔가며 `gugu(dan, 1)` 을 호출.
2. 각 단마다 재귀가 `num = 1`부터 시작해 `num = 9`까지 진행.

### 동작 과정 (2단 예시)

`gugu(2,1)`이 호출되면 다음과 같이 진행

```
gugu(2, 1)  → 출력: 2 x 1 = 2   → num < 9 이므로 gugu(2, 2) 호출
 └ gugu(2, 2)  → 출력: 2 x 2 = 4   → gugu(2, 3) 호출
    └ gugu(2, 3)  → 출력: 2 x 3 = 6   → gugu(2, 4) 호출
       └ ...
          └ gugu(2, 9)  → 출력: 2 x 9 = 18  → num < 9 거짓, 호출 종료
```

### 콜 스택 (Call Stack) 관점

함수가 호출될 때마다 **스택에 쌓이고**, 종료되면 역순으로 **하나씩 빠져나옴**.

```
[호출 시 - 쌓이는 중]          [종료 후 - 풀리는 중]

 gugu(2, 9)  ← 맨 위            gugu(2, 9) 종료
 gugu(2, 8)                     gugu(2, 8) 종료
 ...                            ...
 gugu(2, 2)                     gugu(2, 2) 종료
 gugu(2, 1)  ← 맨 아래          gugu(2, 1) 종료
```

`gugu(2, 9)`가 먼저 끝나고, 그 다음 `gugu(2, 8)`이 끝나는 식으로 **가장 나중에 호출된 함수가 가장 먼저 종료** 된다.

<sub>(**LIFO** : **L**ast **I**n, **F**isrt **O**ut)</sub>

### 반복문 vs 재귀 호출

|    구분     |   반복문    |                  재귀 호출                  |
| :---------: | :---------: | :-----------------------------------------: |
|  코드 길이  | 비교적 간단 |             문제에 따라 더 간결             |
|   메모리    |  적게 사용  |          호출마다 스택 메모리 사용          |
| 적합한 경우 |  단순 반복  | 트리 탐색, 팩토리얼, 피보나치, 분할 정복 등 |

---

# 14주차

## 삽입 정렬

- 기존 데이터 중에서 자신의 위치를 찾아 데이터를 삽입하는 정렬
- 배열을 2개 사용하는 것보다 **배열 하나에서 데이터를 정렬하는 방식**이 더 효율적.

## 버블 정렬 (Bubble Sort)

- 첫 번쨰 값부터 시작해서 **바로 앞뒤 데이터를 비교하여 큰 것은 뒤로 보내는 방법**을 사용하는 정렬
- 정렬을 위해 비교하는 모양이 거품(Bubble) 처럼 생긴 것에서 이름 유래

## 퀵 정렬 (Quick Sort)

- 기준을 하나 뽑은 후 기준보다 작은 그룹과 큰 그룹을 나누어 다시 각 그룹으로 정렬하는 방법
