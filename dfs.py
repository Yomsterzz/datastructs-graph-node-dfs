class Node():
    def __init__(self, max):
        self.max = max
        self.adjacent_nodes = [[] for i in range(self.max)]
        
    def add_neighbour(self, v1, v2):
        self.adjacent_nodes[v1].append(v2)
        self.adjacent_nodes[v2].append(v1)
    
    def show_neighbours(self):
        print(self.adjacent_nodes)
        
    def DFS(self, starting_node):
        visited = [False] * self.max
        back_track = [False] * self.max
        result = []
        back_stack = []
        queue = []
        queue.append(starting_node)
        back_stack.append(starting_node)
        while len(queue) > 0:
            temp = queue.pop()
            if not visited[temp]:
                result.append(temp)
                visited[temp] = True 
                for node in self.adjacent_nodes[temp]:
                    queue.append(node)
        print(result)
        
cool_node = Node(6)
cool_node.add_neighbour(2,3)
cool_node.add_neighbour(3,4)
cool_node.add_neighbour(1,5)
cool_node.add_neighbour(3,1)
cool_node.add_neighbour(0,2)
cool_node.show_neighbours()
cool_node.DFS(3)