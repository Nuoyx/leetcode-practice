# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head
        
        slow = head
        fast = head.next

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        mid = slow
        righthead = slow.next
        mid.next = None
        
        left = self.sortList(head)
        right = self.sortList(righthead)

        
        return self.merge(left, right)

    def merge(self, left, right):
        if left.val < right.val:
            head = left
            left = left.next
        else:
            head = right
            right = right.next
        temp = head
        while left is not None and right is not None:
            if left.val < right.val:
                temp.next = left
                left = left.next
            else:
                temp.next = right
                right = right.next
            
            temp = temp.next
        if left is None:
            temp.next = right
        else:
            temp.next = left
        
        return head
