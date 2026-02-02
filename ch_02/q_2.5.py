# sum lists
from linked_list import LinkedList
import unittest


def sum_ll(l1, l2):
    p1 = l1.head
    p2 = l2.head

    carry = 0
    l3 = LinkedList()

    while p1 is not None and p2 is not None:
        total = p1.value + p2.value + carry
        l3.insert(total % 10)
        carry = total // 10
        p1, p2 = p1.next, p2.next

    p = p1 if p1 is not None else p2

    while p is not None:
        total = p.value  + carry
        l3.insert(total % 10)
        carry = total // 10
        p = p.next

    if carry > 0:
        l3.insert(carry)

    return l3

def sum_ll_forward(l1, l2, carry):
    def pad(ll, padding):
        for _ in range(padding):
            ll.prepend(0)

    pad(l1 if len(l1) < len(l2) else l2, abs(len(l1) - len(l2)))

    l3 = LinkedList()

    def sum_recur(l1, l2):
        if l1 is None and l2 is None:
            return 0

        carry = sum_recur(l1.next, l2.next)
        total = l1.value + l2.value + carry
        l3.prepend(total % 10)
        return total // 10

    carry = sum_recur(l1.head, l2.head)
    if carry:
        l3.prepend(carry)

    return l3

# Unit Tests
class TestSumLinkedLists(unittest.TestCase):
    def test_sums_two_lists_of_equal_length(self):
        l1 = LinkedList()
        l2 = LinkedList()
        for val in [7, 1, 6]:
            l1.insert(val)
        for val in [5, 9, 2]:
            l2.insert(val)

        result = sum_ll(l1, l2)
        self.assertEqual(result.to_list(), [2, 1, 9])

    def test_sums_two_lists_with_carry(self):
        l1 = LinkedList()
        l2 = LinkedList()
        for val in [9, 9, 9]:
            l1.insert(val)
        for val in [1]:
            l2.insert(val)

        result = sum_ll(l1, l2)
        self.assertEqual(result.to_list(), [0, 0, 0, 1])

    def test_sums_two_lists_of_different_lengths(self):
        l1 = LinkedList()
        l2 = LinkedList()
        for val in [7, 1]:
            l1.insert(val)
        for val in [5, 9, 2]:
            l2.insert(val)

        result = sum_ll(l1, l2)
        self.assertEqual(result.to_list(), [2, 1, 3])

    def test_sums_two_empty_lists(self):
        l1 = LinkedList()
        l2 = LinkedList()

        result = sum_ll(l1, l2)
        self.assertEqual(result.to_list(), [])

    def test_sums_two_lists_in_forward_order(self):
        l1 = LinkedList()
        l2 = LinkedList()
        for val in [6, 1, 7]:
            l1.insert(val)
        for val in [2, 9, 5]:
            l2.insert(val)

        result = sum_ll_forward(l1, l2, 0)
        self.assertEqual(result.to_list(), [9, 1, 2])

    def test_sums_two_lists_with_carry_in_forward_order(self):
        l1 = LinkedList()
        l2 = LinkedList()
        for val in [9, 9, 9]:
            l1.insert(val)
        for val in [1]:
            l2.insert(val)

        result = sum_ll_forward(l1, l2, 0)
        self.assertEqual(result.to_list(), [1, 0, 0, 0])


loader = unittest.TestLoader()
suite = unittest.TestSuite()
suite.addTests(loader.loadTestsFromTestCase(TestSumLinkedLists))
runner = unittest.TextTestRunner(verbosity=2)
runner.run(suite)
