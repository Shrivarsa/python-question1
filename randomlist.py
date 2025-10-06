class Node:
    def __init__(self, val=0, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random

def copyRandomList(head: 'Node') -> 'Node':
    if not head:
        return None
    
    # Step 1: Insert copied nodes right after original nodes
    curr = head
    while curr:
        newNode = Node(curr.val)
        newNode.next = curr.next
        curr.next = newNode
        curr = newNode.next
    
    # Step 2: Assign random pointers for copied nodes
    curr = head
    while curr:
        if curr.random:
            curr.next.random = curr.random.next
        curr = curr.next.next
    
    # Step 3: Separate the copied list from the original
    curr = head
    copyHead = head.next
    copyCurr = copyHead
    
    while curr:
        curr.next = curr.next.next
        if copyCurr.next:
            copyCurr.next = copyCurr.next.next
        curr = curr.next
        copyCurr = copyCurr.next
    
    return copyHead
