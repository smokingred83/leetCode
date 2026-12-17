class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

def deleteNode(node):
    node.val = node.next.val
    node.next = node.next.next

def deleteNode_old(node):
    current = node
    while current != None:
        current.val = current.next.val
        if current.next.next == None:
            current.next = None
        current = current.next

if __name__ == "__main__":
    node3 = ListNode(3)
    node2 = ListNode(2)
    node1 = ListNode(1)
    node1.next = node2
    node2.next = node3
    deleteNode(node2)
    print("Done")