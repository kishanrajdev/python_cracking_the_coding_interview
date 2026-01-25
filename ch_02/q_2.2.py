# k-th to the last element is singly linked list

from linked_list import LinkedList

# Implementation when we know the length of linkedlist
# If we calculate the length first, and then find the element, T(n) = O(2n)
def kth_to_last_ele(linkedlist, k):
    ll_size = len(linkedlist)
    if ll_size < k or k <= 0:
        return None
    idx = ll_size - k + 1

    counter = 0
    for ele in linkedlist:
        counter += 1
        if counter == idx:
            return ele

# Implementation when len is not supported - T(n) = O(n)
def kth_to_last_ele_2_pointers(linkedlist, k):
    if k <= 0:
        return None
    k_pointer = linkedlist.head
    for idx in range(k):
        if k_pointer is None:
            return None
        k_pointer = k_pointer.next

    ele_pointer = linkedlist.head
    while k_pointer is not None:
        k_pointer = k_pointer.next
        ele_pointer = ele_pointer.next
    return ele_pointer.value

ll = LinkedList()
ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.insert(10)
print(kth_to_last_ele(ll,4))
print(kth_to_last_ele_2_pointers(ll,5))