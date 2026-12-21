"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        
        newNode  = Node(node.val)
        hmap = {node : newNode}

        queue   = deque([node])
        
        while queue:
            curr = queue.pop()
            
            clone_curr = hmap[curr]
            
            for nei in curr.neighbors:
                if nei not in hmap:
                    hmap[nei] = Node(nei.val)
                    queue.append(nei)
                
                clone_curr.neighbors.append( hmap[nei] )
        
        return newNode