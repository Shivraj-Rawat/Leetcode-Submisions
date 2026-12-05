class Solution:
    def removeNthFromEnd(self, head, n):
        dummy = ListNode(0)
        dummy.next = head

        fast = dummy
        slow = dummy

        # Move fast pointer n steps ahead
        for i in range(n):
            fast = fast.next

        # Move both pointers together
        while fast.next:
            fast = fast.next
            slow = slow.next

        # Remove the required node
        slow.next = slow.next.next

        return dummy.next