# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prevNode = None
        currNode = head

        while currNode:
            nextNode = currNode.next # 2
            currNode.next = prevNode #None
            prevNode = currNode # 1
            currNode = nextNode # 2
        
        return prevNode