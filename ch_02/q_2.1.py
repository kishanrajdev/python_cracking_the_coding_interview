# Remove duplicates from linked list

from linked_list import LinkedList

# None of the solution below maintains the order
# eg. 10 -> 20 -> 10 removes the first 10
# both solutions T(n) = O(n^2)

def remove_dups_using_buffer(linkedlist):
    ll_elements = set()
    for ele in linkedlist:
        if ele not in ll_elements:
            ll_elements.add(ele)
        else:
            linkedlist.remove(ele)

def remove_dups_without_buffer(linkedlist):
    if len(linkedlist) < 2:
        return

    curr = linkedlist.head
    forward = curr.next

    while curr.next is not None:
        buffered_next = curr.next
        while forward is not None:
            if curr.value == forward.value:
                linkedlist.remove(curr.value)
                break
            else:
                forward = forward.next
        curr = buffered_next
        forward = curr.next


ll = LinkedList()
ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.insert(10)
# ll.insert(40)

# remove_dups_using_buffer(ll)
remove_dups_without_buffer(ll)

ll = LinkedList()
ll.insert(10)
ll.insert(10)
remove_dups_without_buffer(ll)

ll = LinkedList()
ll.insert(10)
ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.insert(30)
remove_dups_without_buffer(ll)

print(repr(ll))

ll = LinkedList()
ll.insert(10)
ll.insert(20)
ll.insert(10)
ll.insert(10)

remove_dups_without_buffer(ll)
print(repr(ll))