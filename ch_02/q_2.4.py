# Partition around x, such than all node less than x comes before elements >= x

from linked_list import LinkedList

def partition(linkedlist: LinkedList, x):
    smaller_list = LinkedList()
    greater_equal_list = LinkedList()

    org_ll_node = linkedlist.head

    while org_ll_node is not None:
        if org_ll_node.value < x:
            smaller_list.insert(org_ll_node.value)
        else:
            greater_equal_list.insert(org_ll_node.value)
        org_ll_node = org_ll_node.next


    if smaller_list.head is None:
        return greater_equal_list

    smaller_list.tail.next = greater_equal_list.head
    smaller_list.tail = greater_equal_list.tail if greater_equal_list.tail else smaller_list.tail

    # mutate original linkedlist to have new head
    linkedlist.head = smaller_list.head
    linkedlist.tail = smaller_list.tail


def partition_inplace(linkedlist: LinkedList, x):
    smaller_ele = linkedlist.head
    runner = linkedlist.head

    while runner is not None:
        if runner.value < x:
            # Swap values
            smaller_ele.value, runner.value = runner.value, smaller_ele.value
            smaller_ele = smaller_ele.next
        runner = runner.next

ll = LinkedList()
ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.insert(10)
ll.insert(5)
ll.insert(50)
ll.insert(2)

# ll = partition(ll, 30)
partition(ll, 30)
print(repr(ll))
# ll.insert(40)
