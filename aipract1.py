# Name-Janvi Yadav    Roll no-B-03
graph = {
  '5' : ['3','7'],
  '3' : ['2', '4'],
  '7' : ['8'],
  '2' : [],
  '4' : ['8'],
  '8' : []
}

visited = set() # Set to keep track of visited nodes of graph.

def dfs(visited, graph, node):  #function for dfs
    if node not in visited:
        print (node)
        visited.add(node)
        for neighbour in graph[node]:
            dfs(visited, graph, neighbour)

print("Following is the Depth-First Search :- ")
dfs(visited, graph, '5')


from collections import deque

graph = {
  '5' : ['3','7'],
  '3' : ['2', '4'],
  '7' : ['8'],
  '2' : [],
  '4' : ['8'],
  '8' : []
}

visited = set()              # use set for faster lookup
queue = deque()              # use deque instead of list

def bfs(visited, graph, node):
    visited.add(node)
    queue.append(node)

    while queue:
        m = queue.popleft()  # removes from front efficiently
        print(m, end=" ")

        for neighbour in graph[m]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

print("Following is the Breadth-First Search :- ")
bfs(visited, graph, '5')

# graph = {
#   '5' : ['3','7'],
#   '3' : ['2', '4'],
#   '7' : ['8'],
#   '2' : [],
#   '4' : ['8'],
#   '8' : []
# }

# visited = [] # List for visited nodes.
# queue = []     #Initialize a queue

# def bfs(visited, graph, node): #function for BFS
#   visited.append(node)
#   queue.append(node)

#   while queue:          # Creating loop to visit each node
#     m = queue.pop(0)
#     print (m, end = " ")

#     for neighbour in graph[m]:
#       if neighbour not in visited:
#         visited.append(neighbour)
#         queue.append(neighbour)

# # Driver Code
# print("Following is the Breadth-First Search :- ")
# bfs(visited, graph, '5')    # function calling
# from collections import deque

# graph = {
#   '5' : ['3','7'],
#   '3' : ['2', '4'],
#   '7' : ['8'],
#   '2' : [],
#   '4' : ['8'],
#   '8' : []
# }

# visited = set()              # use set for faster lookup
# queue = deque()              # use deque instead of list

# def bfs(visited, graph, node):
#     visited.add(node)
#     queue.append(node)

#     while queue:
#         m = queue.popleft()  # removes from front efficiently
#         print(m, end=" ")

#         for neighbour in graph[m]:
#             if neighbour not in visited:
#                 visited.add(neighbour)
#                 queue.append(neighbour)

# print("Following is the Breadth-First Search :- ")
# bfs(visited, graph, '5')
