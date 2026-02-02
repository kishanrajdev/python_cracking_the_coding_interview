# Delete a given node in a singly linked list (node is not tail, it is in middle), only access to that node is given
# Use that node and swap value with next node, and delete next node

def delete_given_node(node):
    node.value = node.next.value
    node.next = node.next.next
