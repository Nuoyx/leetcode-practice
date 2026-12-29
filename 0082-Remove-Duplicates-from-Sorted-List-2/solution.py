# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if head is None: 
            return None
        
        temp = head
        dup_set = set()
        while temp is not None:
            if temp.next is not None:
                if temp.val == temp.next.val:
                    dup_set.add(temp.val)
            temp = temp.next

        while head.val in dup_set:
            head = head.next
            if head is None:
                return None

        temp = head
        while temp is not None:
            if temp.next is None:
                return head
            
            while temp.next.val in dup_set:
                temp.next = temp.next.next
                if temp.next is None:
                    return head

            temp = temp.next

        return head
        
        