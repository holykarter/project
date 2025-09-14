# Singly Linked List in Python — from scratch, with a short demo
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Callable, Iterable, Iterator, Optional

@dataclass
class _Node:
    value: Any
    next: Optional[_Node] = None # should make non define error since _node is not define  yet , ( still don't know the point of doing that

class SinglyLinkedList:
    """
    Minimal, well-behaved singly linked list.
    O(1): prepend, append (amortized constant with tail pointer), pop_left
    O(n): get, set, insert (by index), remove (by value), pop (from end), find, reverse (but in-place & O(1) extra space)
    """
    def __init__(self, iterable: Optional[Iterable[Any]] = None) -> None:
        self.head: Optional[_Node] = None
        self.tail: Optional[_Node] = None
        self._len = 0
        if iterable:
            for x in iterable:
                self.append(x)

    def __len__(self) -> int:
        return self._len

    def __iter__(self) -> Iterator[Any]:
        cur = self.head
        while cur:
            yield cur.value
            cur = cur.next

    def __repr__(self) -> str:
        return f"SinglyLinkedList([{', '.join(repr(x) for x in self)}])"

    # ---- Core helpers ----
    def _node_at(self, index: int) -> _Node:
        """Return node at index (0-based). Raise IndexError if out of range."""
        if index < 0 or index >= self._len:
            raise IndexError("index out of range")
        cur = self.head
        for _ in range(index):
            assert cur is not None # why an assertion , what happen f is none ( because the code while crush as assertion does)
            cur = cur.next
        assert cur is not None # i think only possible case is when  the no node , self.heald = None, i don't knwo if i'm right ( even i don't see the purpose of this line 
        return cur

    # ---- Fast O(1) operations ----
    def prepend(self, value: Any) -> None: #what this type means ( --. none) 
        """Insert at head in O(1)."""
        node = _Node(value, self.head) # set node.next top the current head
        self.head = node # set the current head to  the new node so is the head now 
        if self.tail is None:  # first element
            self.tail = node
        self._len += 1 # what means _lens

    def append(self, value: Any) -> None: # there any langauare where a function can return really anything (word) not even any none type 
        """Insert at tail in O(1) with tail pointer."""
        node = _Node(value, None)
        if self.tail is None: # what in this context in means ! 
            self.head = self.tail = node 
        else:
            self.tail.next = node #  why self.tail.next and self.tail point to the same node
            self.tail = node
        self._len += 1

    def pop_left(self) -> Any: #pop beginning
        """Remove from head in O(1)."""
        if self.head is None:
            raise IndexError("pop_left from empty list") # i don;t knwo about error 
        node = self.head # we stock the current node into node ( variable) 
        self.head = node.next # set the curreant head to the previous node next element
        if self.head is None:  # list became empty
            self.tail = None
        self._len -= 1
        return node.value

    # ---- O(n) operations (require traversal) ----
    def get(self, index: int) -> Any:
        return self._node_at(index).value

    def set(self, index: int, value: Any) -> None:
        self._node_at(index).value = value

    def insert(self, index: int, value: Any) -> None:
        """Insert before position index. index==len is append."""
        if index < 0 or index > self._len:
            raise IndexError("index out of range")
        if index == 0:
            self.prepend(value)
            return
        if index == self._len:
            self.append(value)
            return
        prev = self._node_at(index - 1)
        node = _Node(value, prev.next)
        prev.next = node
        self._len += 1

    def pop(self) -> Any:
        """Remove last item. O(n) because singly list must find prev of tail."""
        if self.head is None: # (1) 
            raise IndexError("pop from empty list")
        if self.head is self.tail:
            val = self.head.value
            self.head = self.tail = None
            self._len -= 1
            return val
        # find node before tail
        prev = self.head
        while prev.next is not self.tail:
            prev = prev.next
            assert prev is not None  #
        assert self.tail is not None  #  usefull after all
        val = self.tail.value
        prev.next = None
        self.tail = prev
        self._len -= 1
        return val

    def remove(self, value: Any) -> bool:
        """Remove first occurrence of value; return True if found."""
        prev = None
        cur = self.head
        while cur: # cur as bool = true so we can use in the loop , can;te explain all 
            if cur.value == value:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next 
                if cur is self.tail:
                    self.tail = prev
                self._len -= 1
                return True
            prev, cur = cur, cur.next
        return False # in which case we can't return anything

    def find(self, predicate: Callable[[Any], bool]) -> Optional[int]:
        """Return index of first value matching predicate; else None."""
        idx = 0
        cur = self.head
        while cur:
            if predicate(cur.value):
                return idx
            idx += 1
            cur = cur.next
        return None

    def reverse(self) -> None:
        """In-place O(n), O(1) extra space."""
        prev = None
        cur = self.head
        self.tail = self.head
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        self.head = prev


# ---- Demo: show when each method is useful ----
def demo():
    print("Create with iterable & append (queue-like build):")
    ll = SinglyLinkedList([1, 2, 3])
    print(" start:", ll)
    ll.append(4)     # O(1)
    ll.append(5)
    print(" after appends:", ll)

    print("\nPrepend (stack-at-head or building reversed):")
    ll2 = SinglyLinkedList()
    for x in [3, 2, 1]:
        ll2.prepend(x)  # O(1)
    print(" built via prepend:", ll2)

    print("\nQueue operations (FIFO): append -> pop_left")
    q = SinglyLinkedList()
    for job in ["A", "B", "C"]:
        q.append(job)           # enqueue
    print(" queue:", q)
    print(" dequeue:", q.pop_left())  # O(1)
    print(" queue now:", q)

    print("\nStack using head (LIFO): prepend -> pop_left")
    st = SinglyLinkedList()
    for x in [10, 20, 30]:
        st.prepend(x)  # push
    print(" stack:", st)
    print(" pop:", st.pop_left())  # pop
    print(" stack now:", st)

    print("\nInsert in middle (needs traversal):")
    print(" before:", ll)
    ll.insert(2, 99)  # O(n)
    print(" after insert at index 2:", ll)

    print("\nRemove a value (first occurrence):")
    print(" before:", ll)
    ll.remove(3)  # O(n)
    print(" after remove 3:", ll)

    print("\nPop last (singly list must traverse):")
    print(" before:", ll)
    print(" popped:", ll.pop())  # O(n)
    print(" after:", ll)

    print("\nReverse in-place:")
    print(" before:", ll)
    ll.reverse()  # O(n)
    print(" after:", ll)

    print("\nFind by predicate (first even):")
    idx = ll.find(lambda v: v % 2 == 0)
    print(" first even index:", idx, "value:", ll.get(idx) if idx is not None else None)

demo()



''' misconception 
Great! I’ll explain **only the commented part** (and just what’s needed around it).

```python
# find node before tail
prev = self.head
while prev.next is not self.tail:
    prev = prev.next
    assert prev is not None  # <-- your question
```

### What does `assert prev is not None` mean here?

* `assert <condition>` is a **sanity check** used during development.
* If the condition is **True**, nothing happens.
* If the condition is **False**, Python raises an **AssertionError** and **stops** the function right there.

So this line says:

> “After moving `prev` forward, `prev` must **still** be a real node (not `None`). If it’s `None`, something is wrong with the list’s structure or with `self.tail`.”

### Why could `prev` ever become `None`?

* In a **well-formed** singly linked list where `self.tail` is actually the last node and is **reachable** from `self.head`, `prev` should **never** become `None` while searching for the node before `tail`.
* `prev` would become `None` only if:

  * the list is **corrupted** (e.g., a `.next` is `None` before we reach `tail`), or
  * `self.tail` is **wrong** (not actually in the chain), or
  * there’s some logic bug breaking the invariant “tail is the last reachable node from head”.

### What happens *if* `prev` is `None`?

* The `assert prev is not None` **fails** → Python raises **AssertionError** immediately.
* The loop does **not** “continue” or “stop normally”; the function **aborts** with that error.
* (Without the `assert`, the **next** loop check `while prev.next ...` would crash anyway with an `AttributeError` because `None` has no `.next`. The `assert` just fails **earlier and more clearly**.)

### One subtle note

* `assert` statements can be **disabled** when running Python with optimizations (`python -O`). In that case, if the structure is bad, you’d likely hit the `AttributeError` on the next `while` check instead.

**Bottom line:**
That `assert` is a **defensive invariant check**: in a correct list, `prev` should never be `None` while walking toward `tail`. If it is, we raise an error immediately because the data structure invariants are broken.

'''
